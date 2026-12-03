"""Update marked indexes only; leave prose and detailed research notes untouched."""
import argparse
from collections import Counter
from pathlib import Path
import sys

try:
    from .catalog import ROOT, CATEGORIES, detail, load_records, validate_records
except ImportError:
    from catalog import ROOT, CATEGORIES, detail, load_records, validate_records


def replace_block(text, name, content):
    start = f'<!-- BEGIN GENERATED: {name} -->'
    end = f'<!-- END GENERATED: {name} -->'
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f'expected one marker pair for {name}')
    before, remaining = text.split(start)
    _, after = remaining.split(end)
    return before + start + '\n\n' + content.rstrip() + '\n\n' + end + after


def category_table(records, prefix=''):
    counts = Counter(p['primary'] for p in records)
    text = f'**{len(records)} papers**, counted once by primary category.\n\n'
    text += '| Category | Papers |\n|---|---:|\n'
    for category, (name, _) in CATEGORIES.items():
        count = str(counts[category]) if counts[category] else '0 (cross-references)'
        text += f'| [{name}]({prefix}{category}.md) | {count} |\n'
    return text


def paper_index(records, prefix=''):
    sections = []
    for category, (name, _) in CATEGORIES.items():
        group = [p for p in records if p['primary'] == category]
        if group:
            lines = [f'### {name}', '']
            lines.extend(f"- [{p['title']}]({detail(p, prefix)}) ({p['year']}) — {p['description']}。" for p in group)
            sections.append('\n'.join(lines))
    return '\n\n'.join(sections)


def inventory(records):
    text = '| ID | Supplied title | Year | Primary | Secondary | Source | Verification |\n|---|---|---:|---|---|---|---|\n'
    for p in records:
        title = p['title'] if p['id'] == 'cyberclear' else p['source_heading']
        text += f"| {p['id']} | [{title}]({p['url']}) | {p['year']} | {p['primary']} | {', '.join(p['secondary']) or '—'} | {p['source']} | {p['verification']} |\n"
    text += '\n## Metadata issues & version notes\n\n'
    text += '\n'.join(f"- **{p['id']}**: {p['note']} [来源]({p['evidence']})" for p in records if p.get('note'))
    return text


def render(records, root=ROOT):
    """Read existing documents, replacing only explicitly generated regions."""
    outputs = {}
    for name in ('README.md', 'papers/README.md'):
        text = (root / name).read_text(encoding='utf-8')
        prefix = 'papers/' if name == 'README.md' else ''
        text = replace_block(text, 'categories', category_table(records, prefix))
        if name == 'README.md':
            text = replace_block(text, 'paper-index', paper_index(records))
        outputs[name] = text
    for category in CATEGORIES:
        name = f'papers/{category}.md'
        text = (root / name).read_text(encoding='utf-8')
        primary = [p for p in records if p['primary'] == category]
        secondary = [p for p in records if category in p['secondary']]
        index = '\n'.join(f"- [{p['title']}](#{p['id']}) ({p['year']}) — {p['description']}。" for p in primary)
        if not primary:
            index = 'This category is a cross-reference index; complete entries appear in their primary categories.'
        crossrefs = '\n'.join(f"- [{p['title']}]({detail(p, '../')}) ({p['year']}) — {p['description']}。" for p in secondary)
        if secondary:
            crossrefs = '## Cross-references\n\n' + crossrefs
        text = replace_block(text, 'category-index', index)
        text = replace_block(text, 'cross-references', crossrefs)
        outputs[name] = text
    name = 'resources/inventory.md'
    outputs[name] = replace_block((root / name).read_text(encoding='utf-8'), 'inventory', inventory(records))
    return outputs


def stale_files(outputs, root=ROOT):
    return [name for name, content in outputs.items() if not (root / name).is_file() or (root / name).read_text(encoding='utf-8') != content]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail if indexes need regeneration; do not write')
    args = parser.parse_args()
    try:
        records = load_records()
        errors = validate_records(records)
        if errors:
            raise ValueError('\n'.join(errors))
        outputs = render(records)
        stale = stale_files(outputs)
        if args.check:
            if stale:
                print('Stale generated regions: ' + ', '.join(stale))
                return 1
            print(f'Generated indexes match {len(records)} paper records.')
        else:
            for name in stale:
                (ROOT / name).write_text(outputs[name], encoding='utf-8', newline='\n')
            print(f'Updated {len(stale)} files; detailed paper notes and manual sections preserved.')
        return 0
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
