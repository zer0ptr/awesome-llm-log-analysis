from collections import Counter
import json
import re
import unittest

from scripts.catalog import ROOT, load_records


def table_values(text):
    values = []
    for line in text.splitlines():
        if line.startswith('|'):
            for cell in line.split('|')[1:-1]:
                values.extend(re.findall(r'\d[\d,]*(?:\.\d+)*(?:[–—-]\d+)?(?:\s*(?:GiB|MiB|MB|秒|分钟|分|s|轮|条|万条|个))?', cell))
    return sorted(values)


class DocumentationTests(unittest.TestCase):
    def test_experiment_table_values_are_preserved(self):
        baseline = json.loads((ROOT / 'maintenance/editorial/measurement-baseline.json').read_text(encoding='utf-8'))
        self.assertTrue(baseline['table_values'])
        text = (ROOT / 'experiments/README.md').read_text(encoding='utf-8')
        self.assertEqual(baseline['table_values'], table_values(text))
        pattern = r'\d[\d,]*(?:\.\d+)*(?:[–—-]\d+)?(?:\s*(?:GiB|MiB|MB|秒|分钟|分|s|轮|条|万条|个))?'
        self.assertEqual(baseline['body_numeric_tokens'], sorted(re.findall(pattern, text)))
        self.assertEqual(baseline['environment_lines'], [line for line in text.splitlines() if line.startswith(('环境：', '线程：'))])

    def test_editorial_summary_changes_preserve_numerical_results(self):
        ledger = json.loads((ROOT / 'maintenance/editorial/paper-changes.json').read_text(encoding='utf-8'))
        for record in ledger['records']:
            for field, change in record['fields'].items():
                if field not in ('results', 'limitations'):
                    continue
                # Search-engine footnote artifacts are not experimental values.
                old = re.sub(r'(?:arXiv|Orbilu)\+1', '', change['before'])
                self.assertEqual(re.findall(r'\d[\d,.]*', old), re.findall(r'\d[\d,.]*', change['after']), (record['id'], field))

    def test_public_prose_has_no_conversation_attribution(self):
        paths = [ROOT / name for name in ('README.md', 'CONTRIBUTING.md', 'VALIDATION.md')]
        for folder in ('papers', 'benchmarks', 'datasets', 'tools', 'experiments', 'resources'):
            paths.extend((ROOT / folder).glob('*.md'))
        pattern = re.compile(r'用户提供|用户记录|用户调研|用户实验|用户实测|本次项目|本次仓库|本次整理|粘贴产生|本轮|user-provided|ChatGPT|Codex|arXiv\+1|Orbilu\+1', re.I)
        for path in paths:
            self.assertIsNone(pattern.search(path.read_text(encoding='utf-8')), str(path))

    def test_measurement_scope_and_limits_remain_explicit(self):
        text = (ROOT / 'experiments/README.md').read_text(encoding='utf-8')
        for boundary in ('CPU 型号', '物理/逻辑核数', 'RAM 总量', '操作系统版本', '运行日期', '代码提交', '输入校验和', '命令行参数', '随机种子', '计时工具', '内存采样方法', '原始运行日志', '不是一次连续端到端测量', '不是 MORSE 作者原实现的复现', '不是全量数据', '不是随机抽样', 'precision', 'recall', 'F1', '误报分析', '模拟数据'):
            self.assertIn(boundary, text)
        self.assertTrue(all(p['pending_metadata'] is not None for p in load_records()))


if __name__ == '__main__':
    unittest.main()
