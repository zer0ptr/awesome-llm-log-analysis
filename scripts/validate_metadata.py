"""Validate records, full entries, categories, and generated-index consistency."""
import re
import sys
from collections import Counter

try:
    from .catalog import ROOT, CATEGORIES, SUMMARY_FIELDS, load_records, validate_records
    from .generate_index import render, stale_files
except ImportError:
    from catalog import ROOT, CATEGORIES, SUMMARY_FIELDS, load_records, validate_records
    from generate_index import render, stale_files


def full_entries(root=ROOT):
    entries = []
    for path in sorted((root / 'papers').glob('*.md')):
        text = path.read_text(encoding='utf-8')
        for match in re.finditer(r'^#### \[(.+)\]\((\S+)\) \((\d{4})\)$', text, re.M):
            remaining = text[match.end():]
            stop = re.search(r'\n(?:<a id=|<!-- BEGIN GENERATED:|## Cross-references)', remaining)
            body = remaining[:stop.start()] if stop else remaining
            entries.append({'title': match[1], 'url': match[2], 'year': int(match[3]),
                            'category': path.stem, 'body': body, 'path': path})
    return entries


def validate_repository(records, root=ROOT):
    errors = validate_records(records)
    if errors:
        return errors
    entries = full_entries(root)
    counts = Counter(e['title'] for e in entries)
    titles = {p['title'] for p in records}
    errors.extend(f'unexpected full entry: {t}' for t in counts.keys() - titles)
    for p in records:
        matches = [e for e in entries if e['title'] == p['title']]
        if len(matches) != 1:
            errors.append(f"{p['id']}: expected one full entry, found {len(matches)}")
            continue
        e = matches[0]
        if (e['url'], e['year'], e['category']) != (p['url'], p['year'], p['primary']):
            errors.append(f"{p['id']}: entry URL/year/category differs from catalog")
        page = e['path'].read_text(encoding='utf-8')
        if page.count(f'<a id="{p["id"]}"></a>') != 1:
            errors.append(f"{p['id']}: missing or duplicate entry anchor")
        for label, key in [('Authors', 'authors'), ('Venue', 'venue'), ('Keywords', 'keywords')]:
            if f'{label}: {p[key]}\n' not in e['body']:
                errors.append(f"{p['id']}: {key} differs from catalog")
        for label, key in zip(('问题', '方法', '效果', '解决程度与局限'), SUMMARY_FIELDS):
            match = re.search(rf'(?:^|\n){label}：\n\n(.*?)(?=\n\n|\Z)', e['body'], re.S)
            if not match or match[1].strip() != p[key]:
                errors.append(f"{p['id']}: {key} differs from catalog")
    for category in CATEGORIES:
        if not (root / f'papers/{category}.md').is_file():
            errors.append(f'missing category page: {category}')
    try:
        errors.extend(f'stale generated index: {name}' for name in stale_files(render(records, root), root))
    except (ValueError, OSError) as error:
        errors.append(str(error))
    return errors


def main():
    try:
        records = load_records()
        errors = validate_repository(records)
    except (ValueError, OSError) as error:
        errors = [str(error)]
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    pending = sum(p['pending_metadata'] for p in records)
    print(f'Metadata and category indexes valid: {len(records)} records, no duplicates; {pending} bibliographic follow-ups recorded.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
