import csv, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ResultsTest(unittest.TestCase):
    def test_metrics(self):
        with (ROOT/'results/metrics.csv').open() as f: rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),21)
        self.assertEqual(len({(r['model'],r['plane']) for r in rows}),21)
        for r in rows:
            for key in ('accuracy','precision','recall','specificity','f1'):
                self.assertTrue(0<=float(r[key])<=100)
    def test_distribution(self):
        with (ROOT/'dataset/test_distribution.csv').open() as f: rows=list(csv.DictReader(f))
        self.assertEqual(sum(int(r['total']) for r in rows),1600)
if __name__=='__main__': unittest.main()
