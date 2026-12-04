import copy
import hashlib
import json
import unittest

from scripts.catalog import ROOT, SUMMARY_FIELDS, load_records, validate_records
from scripts.validate_metadata import full_entries, validate_repository


class PaperRecordTests(unittest.TestCase):
    def test_real_catalog_is_nonempty_and_valid(self):
        records = load_records()
        self.assertGreater(len(records), 0)
        self.assertEqual([], validate_records(records))
        self.assertEqual(len(records), len({p['id'] for p in records}))

    def test_refactoring_baseline_is_preserved(self):
        baseline = json.loads((ROOT / 'maintenance/validation/baseline.json').read_text(encoding='utf-8'))
        records = {p['id']: p for p in load_records()}
        ledger = json.loads((ROOT / 'maintenance/editorial/paper-changes.json').read_text(encoding='utf-8'))
        amendments = {p['id']: p['fields'] for p in ledger['records']}
        self.assertEqual(len(amendments), len(ledger['records']))
        self.assertTrue(amendments.keys() <= records.keys())
        # New papers may be added without weakening the original content guard.
        for old in baseline['records']:
            p = copy.deepcopy(records[old['id']])
            # Exact, reviewed prose amendments do not replace the historical baseline.
            for field, change in amendments.get(p['id'], {}).items():
                self.assertIn(field, ('source', 'verification', 'note', 'results', 'limitations'))
                self.assertEqual(change['after'], p[field], (p['id'], field))
                self.assertTrue(change['reason'])
                p[field] = change['before']
            for field in ('title', 'url', 'primary', 'secondary'):
                self.assertEqual(old[field], p[field], (p['id'], field))
            for field in SUMMARY_FIELDS:
                self.assertEqual(old['summary_sha256'][field], hashlib.sha256(p[field].encode('utf-8')).hexdigest(), (p['id'], field))
            metadata = {k: v for k, v in p.items() if k not in SUMMARY_FIELDS}
            digest = hashlib.sha256(json.dumps(metadata, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()
            self.assertEqual(old['metadata_sha256'], digest, p['id'])

    def test_each_paper_has_one_complete_primary_entry(self):
        records = load_records()
        self.assertEqual(len(records), len(full_entries()))
        self.assertEqual([], validate_repository(records))

    def test_invalid_records_are_rejected(self):
        records = load_records()
        self.assertTrue(validate_records([]))
        self.assertTrue(validate_records([{}]))
        self.assertTrue(validate_records(records + [copy.deepcopy(records[0])]))
        for field, value in [('id', ''), ('title', ''), ('url', 'https:///missing-host'), ('evidence', 'not-a-url')]:
            changed = copy.deepcopy(records)
            changed[0][field] = value
            self.assertTrue(validate_records(changed), field)


if __name__ == '__main__':
    unittest.main()
