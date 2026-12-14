import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from seisou import csv_label, extract, parse


class TestSeisou(unittest.TestCase):
    def test_full_width(self):
        self.assertEqual(parse("床① １，０００．５㎡ 年３回"), ("床①", "1000.5", "3"))

    def test_reverse(self):
        self.assertEqual(parse("A 年間2回 10m²"), ("A", "10", "2"))

    def test_per_year(self):
        self.assertEqual(parse("B 10平米 6回／年"), ("B", "10", "6"))

    def test_unsupported(self):
        for line in ["床 1㎡ 月2回", "床 10坪 年1回", "照明 年2回 30灯", "", "10㎡ 年1回"]:
            self.assertIsNone(parse(line))

    def test_csv(self):
        self.assertEqual(csv_label("＝ABC"), "'＝ABC")

    def test_pdf(self):
        source = Path(__file__).parent / "examples/sample.pdf"
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "result.csv"
            self.assertEqual(extract(source, out), (5, []))
            with out.open(encoding="utf-8-sig", newline="") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[1], ["1", "3", "東館① 床洗浄", "1200.5", "2"])
            self.assertEqual(rows[-1], ["2", "4", "合計", "300", "1"])
            with self.assertRaises(FileExistsError):
                extract(source, out)

    def test_published_example(self):
        folder = Path(__file__).parent / "examples"
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "sample.csv"
            extract(folder / "sample.pdf", target)
            self.assertEqual(target.read_text(encoding="utf-8-sig"),
                             (folder / "sample.csv").read_text(encoding="utf-8-sig"))

    def test_guide_examples(self):
        self.assertEqual(parse("東棟 床洗浄 年4回 75.5㎡"), ("東棟 床洗浄", "75.5", "4"))
        self.assertEqual(parse("合計 300㎡ 年1回"), ("合計", "300", "1"))

    def test_standalone_lines(self):
        for line in ("床洗浄", "年4回 75.5㎡", "ガラス清掃（年2回）", "ロビー 110㎡ 月2回"):
            with self.subTest(line=line):
                self.assertIsNone(parse(line))
