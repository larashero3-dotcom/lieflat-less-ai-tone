import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from detect import measure_docs


class HeadingCountTest(unittest.TestCase):
    def test_adjacent_headings_are_counted_separately(self):
        text = """# 第一节
## 第二节
这是一段正常正文。它应该只作为段落计入，而不是小标题。"""
        report = measure_docs([("sample.md", text)])

        self.assertEqual(report["meta"]["小标题数"], 2)
        self.assertEqual(report["meta"]["段数"], 1)


if __name__ == "__main__":
    unittest.main()
