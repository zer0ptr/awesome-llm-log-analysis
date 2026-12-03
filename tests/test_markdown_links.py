from io import BytesIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from scripts.check_links import anchors, check_external, check_local_links, external_urls, markdown_links


class MarkdownLinkTests(unittest.TestCase):
    def test_actual_repository_links_resolve(self):
        count, errors = check_local_links()
        self.assertGreater(count, 0)
        self.assertEqual([], errors)
        self.assertGreater(len(external_urls()), 0)

    def test_parser_ignores_code_and_preserves_balanced_urls(self):
        text = '[paper](https://example.org/paper_(v1))\n[local](<file with spaces.md>)\n`[skip](missing.md)`\n```text\n[skip](also-missing.md)\n```\n'
        self.assertEqual(['https://example.org/paper_(v1)', 'file with spaces.md'], list(markdown_links(text)))

    def test_missing_files_and_anchors_are_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'README.md').write_text('# Intro\n[ok](#intro) [bad](#absent) [missing](missing.md)', encoding='utf-8')
            count, errors = check_local_links(root)
            self.assertEqual(3, count)
            self.assertEqual(2, len(errors))

    def test_repeated_heading_anchors(self):
        found = anchors('# Overview\n# Overview\n## A & B\n<a id="paper-id"></a>')
        self.assertTrue({'overview', 'overview-1', 'a--b', 'paper-id'} <= found)

    def test_remote_failures_are_separate_categories(self):
        url = 'https://example.org/paper'
        for status, result in [(403, 'blocked-or-error'), (404, 'broken'), (410, 'broken'), (503, 'blocked-or-error')]:
            with patch('scripts.check_links.urlopen', side_effect=HTTPError(url, status, 'test', {}, None)):
                self.assertEqual(result, check_external(url)['result'])
        with patch('scripts.check_links.urlopen', side_effect=URLError('TLS verification failed')):
            self.assertEqual('unverified', check_external(url)['result'])

    def test_http_success_and_challenge_are_distinct(self):
        for body, result in [(b'<title>Research paper</title>', 'reachable'), (b'<title>Just a moment...</title>', 'challenge')]:
            response = BytesIO(body)
            response.status = 200
            response.url = 'https://example.org/paper'
            with patch('scripts.check_links.urlopen', return_value=response):
                self.assertEqual(result, check_external(response.url)['result'])


if __name__ == '__main__':
    unittest.main()
