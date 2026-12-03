"""Shared catalog paths and record checks (Python 3.10+, standard library)."""
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    'general-log-analysis': ('General Log Analysis', 'Surveys and general log understanding'),
    'security-log-analysis': ('Security Log Analysis', 'Security monitoring and investigation; cross-reference index'),
    'apt-analysis': ('APT Analysis & Attack Provenance', 'Attack investigation, reconstruction, and causal evidence'),
    'log-analysis-agents': ('Log Analysis Agents', 'Agent workflows, tool use, and memory; cross-reference index'),
    'alert-analysis': ('Alert Analysis & Correlation', 'Alert triage and event correlation'),
    'system-debug-logs': ('System & DEBUG Log Analysis', 'System log anomaly detection and diagnosis'),
    'root-cause-analysis': ('Root Cause Analysis', 'Cloud incident and microservice root cause analysis'),
    'log-processing-infrastructure': ('Log Processing Infrastructure', 'Traditional parsing, compression, and search'),
}
TEXT_FIELDS = ('id', 'title', 'url', 'authors', 'venue', 'keywords', 'primary',
               'description', 'source', 'source_heading', 'verification', 'evidence',
               'problem', 'method', 'results', 'limitations')
SUMMARY_FIELDS = ('problem', 'method', 'results', 'limitations')


def load_records(root=ROOT):
    records = json.loads((root / 'data/papers.json').read_text(encoding='utf-8'))
    if not isinstance(records, list) or not records:
        raise ValueError('data/papers.json must contain a non-empty list of records')
    return records


def valid_url(value):
    if not isinstance(value, str) or re.search(r'\s', value):
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme in ('https', 'http') and bool(parsed.hostname) and parsed.port != 0
    except ValueError:
        return False


def validate_records(records):
    errors = []
    if not isinstance(records, list) or not records:
        return ['paper catalog must be a non-empty list']
    for i, record in enumerate(records):
        if not isinstance(record, dict):
            errors.append(f'record {i}: expected object')
            continue
        label = record.get('id', f'record {i}')
        for field in TEXT_FIELDS:
            if not isinstance(record.get(field), str) or not record[field].strip():
                errors.append(f'{label}: missing or invalid {field}')
        if not isinstance(record.get('year'), int) or isinstance(record.get('year'), bool) or not 1900 <= record['year'] <= 2100:
            errors.append(f'{label}: invalid year')
        if not isinstance(record.get('id'), str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', record['id']):
            errors.append(f'{label}: invalid ID')
        primary = record.get('primary')
        if not isinstance(primary, str) or primary not in CATEGORIES:
            errors.append(f'{label}: invalid primary category')
        secondary = record.get('secondary')
        if not isinstance(secondary, list) or any(not isinstance(c, str) or c not in CATEGORIES for c in secondary):
            errors.append(f'{label}: invalid secondary categories')
        elif len(secondary) != len(set(secondary)) or primary in secondary:
            errors.append(f'{label}: duplicate or redundant secondary category')
        for field in ('url', 'evidence'):
            if not valid_url(record.get(field)):
                errors.append(f'{label}: missing or malformed {field}')
        if not isinstance(record.get('pending_metadata'), bool):
            errors.append(f'{label}: missing pending_metadata flag')
    for field in ('id', 'title', 'url'):
        values = [r[field].strip().casefold() for r in records if isinstance(r, dict) and isinstance(r.get(field), str)]
        errors.extend(f'duplicate {field}: {value}' for value, count in Counter(values).items() if count > 1)
    return errors


def detail(record, prefix=''):
    return f"{prefix}papers/{record['primary']}.md#{record['id']}"
