"""check_refs.py 的标准库 unittest：合格样例通过、问题样例报错。"""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "check_refs.py"


def run(sample: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(ROOT / "examples" / sample)],
        capture_output=True, text=True, encoding="utf-8",
    )


class TestCheckRefs(unittest.TestCase):
    def test_good_sample_passes(self):
        r = run("sample-thesis.md")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("检查通过", r.stdout)

    def test_broken_sample_reports_problems(self):
        r = run("sample-broken.md")
        self.assertEqual(r.returncode, 1, r.stdout)
        for keyword in ("重复编号", "文末缺失", "正文未引用", "不连续", "占位"):
            self.assertIn(keyword, r.stdout)


if __name__ == "__main__":
    unittest.main()
