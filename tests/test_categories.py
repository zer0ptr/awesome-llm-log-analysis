import copy
from pathlib import Path
import tempfile
import unittest

from scripts.catalog import ROOT, CATEGORIES, load_records, validate_records
from scripts.generate_index import render, replace_block, stale_files
from scripts.validate_metadata import validate_repository


class CategoryTests(unittest.TestCase):
    def test_primary_and_secondary_categories_exist(self):
        for p in load_records():
            self.assertIn(p['primary'], CATEGORIES)
            self.assertTrue((ROOT / f"papers/{p['primary']}.md").is_file())
            for category in p['secondary']:
                self.assertIn(category, CATEGORIES)
                self.assertTrue((ROOT / f'papers/{category}.md').is_file())

    def test_invalid_classification_is_rejected(self):
        for field, value in [('primary', 'unknown'), ('secondary', ['unknown']), ('secondary', 'apt-analysis')]:
            records = copy.deepcopy(load_records())
            records[0][field] = value
            self.assertTrue(validate_records(records))

    def test_generated_indexes_are_current_and_deterministic(self):
        first = render(load_records())
        self.assertEqual(first, render(load_records()))
        self.assertEqual([], stale_files(first))
        # Render a second time after writing to a disposable repository copy.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, body in first.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(body, encoding='utf-8')
            self.assertEqual(first, render(load_records(), root))

    def test_manual_prose_and_research_notes_survive_generation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, body in render(load_records()).items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(body, encoding='utf-8')
            for name in ('README.md', 'papers/apt-analysis.md'):
                path = root / name
                original = path.read_text(encoding='utf-8')
                # Prose and a changed note outside the generated blocks must survive.
                edited = original + '\nManual editorial note.\n'
                if name.startswith('papers/'):
                    edited = edited.replace('现有安全 Agent 基准', '测试手写正文：现有安全 Agent 基准', 1)
                path.write_text(edited, encoding='utf-8')
                self.assertEqual(edited, render(load_records(), root)[name])

    def test_missing_markers_fail_without_replacing_document(self):
        with self.assertRaises(ValueError):
            replace_block('Manually maintained text', 'categories', 'new')

    def test_duplicate_full_entry_is_detected(self):
        outputs = render(load_records())
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, body in outputs.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(body, encoding='utf-8')
            path = root / 'papers/apt-analysis.md'
            path.write_text(path.read_text(encoding='utf-8') * 2, encoding='utf-8')
            self.assertTrue(any('expected one full entry' in e for e in validate_repository(load_records(), root)))


if __name__ == '__main__':
    unittest.main()
