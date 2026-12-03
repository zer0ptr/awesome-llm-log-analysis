"""Check Markdown paths/anchors; report external access separately from local errors."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit, urlunsplit
from urllib.request import Request, urlopen

try:
    from .catalog import ROOT
except ImportError:
    from catalog import ROOT


def markdown_files(root=ROOT):
    return sorted(p for p in root.rglob('*.md') if not any(part in {'.git', '.venv', '__pycache__'} for part in p.relative_to(root).parts))


def strip_code(text):
    text = re.sub(r'^(`{3,}|~{3,})[^\n]*\n.*?^\1\s*$', '', text, flags=re.M | re.S)
    return re.sub(r'`[^`\n]+`', '', text)


def markdown_links(text):
    """Inline links/images (balanced URL parentheses) and reference-style links."""
    text = strip_code(text)
    definitions = dict(re.findall(r'^\s{0,3}\[([^\]]+)\]:\s*<?(\S+?)>?(?:\s+"[^"]*")?\s*$', text, re.M))
    definitions = {key.casefold(): value for key, value in definitions.items()}
    for match in re.finditer(r'!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(', text):
        i = match.end()
        start = i
        depth = 1
        angle = i < len(text) and text[i] == '<'
        if angle:
            end = text.find('>', i + 1)
            if end >= 0:
                yield text[i + 1:end]
            continue
        while i < len(text):
            char = text[i]
            if char == '\\':
                i += 2
                continue
            if char == '(':
                depth += 1
            elif char == ')':
                depth -= 1
                if depth == 0:
                    break
            elif char.isspace() and depth == 1:
                break
            i += 1
        if i > start:
            yield text[start:i]
    for match in re.finditer(r'!?\[([^\]]+)\]\[([^\]]*)\]', text):
        key = (match[2] or match[1]).casefold()
        yield definitions.get(key, f'#undefined-reference-{key}')
    # Definitions are URLs in their own right, including unused definitions.
    yield from definitions.values()


def anchors(text):
    text = re.sub(r'^(`{3,}|~{3,})[^\n]*\n.*?^\1\s*$', '', text, flags=re.M | re.S)
    result = set(re.findall(r'<(?:a|h[1-6])\b[^>]*(?:id|name)=[\"\']([^\"\']+)[\"\']', text))
    counts = Counter()
    for title in re.findall(r'^#{1,6}\s+(.+?)(?:\s+#+)?\s*$', text, re.M):
        title = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', title)
        title = re.sub(r'<[^>]+>', '', title).lower()
        slug = ''.join(c for c in title if c in '-_ ' or not unicodedata.category(c).startswith(('P', 'S'))).replace(' ', '-')
        n = counts[slug]
        counts[slug] += 1
        result.add(slug if n == 0 else f'{slug}-{n}')
    return result


def check_local_links(root=ROOT):
    errors = []
    checked = 0
    for path in markdown_files(root):
        for target in markdown_links(path.read_text(encoding='utf-8')):
            try:
                parsed = urlsplit(target)
            except ValueError:
                errors.append(f'{path.relative_to(root)}: malformed link {target}')
                continue
            if parsed.scheme or parsed.netloc:
                continue
            checked += 1
            dest = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path.resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.is_file():
                errors.append(f'{path.relative_to(root)}: missing local file {target}')
            elif parsed.fragment and dest.suffix == '.md' and unquote(parsed.fragment) not in anchors(dest.read_text(encoding='utf-8')):
                errors.append(f'{path.relative_to(root)}: missing anchor {target}')
    return checked, errors


def external_urls(root=ROOT):
    urls = set()
    for path in markdown_files(root):
        # Historical maintenance evidence can intentionally mention dead URLs.
        if 'maintenance' in path.relative_to(root).parts:
            continue
        for link in markdown_links(path.read_text(encoding='utf-8')):
            parsed = urlsplit(link)
            if parsed.scheme in ('http', 'https'):
                urls.add(urlunsplit(parsed._replace(fragment='')))
    return sorted(urls)


def check_external(url, timeout=20):
    try:
        request = Request(url, headers={'User-Agent': 'awesome-llm-log-analysis-link-check/1.0'})
        with urlopen(request, timeout=timeout) as response:
            sample = response.read(65536).decode('utf-8', errors='replace').lower()
            title = re.search(r'<title[^>]*>(.*?)</title>', sample, re.S)
            title = title[1] if title else ''
            challenge = "verify that you're not a robot" in sample or any(s in title for s in ('just a moment', 'checking your browser', 'captcha', 'access denied'))
            return {'url': url, 'status': response.status, 'final_url': response.url,
                    'result': 'challenge' if challenge else 'reachable'}
    except HTTPError as error:
        return {'url': url, 'status': error.code, 'result': 'broken' if error.code in (404, 410) else 'blocked-or-error'}
    except (URLError, OSError, ValueError) as error:
        return {'url': url, 'result': 'unverified', 'error': str(error)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local-only', action='store_true', help='offline check; do not replace the external report')
    args = parser.parse_args()
    count, errors = check_local_links()
    print(f'Local Markdown links: {count} checked; {len(errors)} errors.')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
    if not args.local_only:
        with ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(check_external, external_urls()))
        output = ROOT / 'maintenance/validation/link-check.json'
        report = {'checked_at_utc': datetime.now(timezone.utc).isoformat(),
                  'scope': 'Current Markdown outside maintenance/; historical evidence excluded.',
                  'note': 'HTTP reachability is separate from bibliographic and full-text verification.',
                  'links': results}
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('External links (advisory): ' + json.dumps(dict(Counter(r['result'] for r in results)), sort_keys=True))
    # Remote outages and blocked sites are advisory; local defects fail validation.
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
