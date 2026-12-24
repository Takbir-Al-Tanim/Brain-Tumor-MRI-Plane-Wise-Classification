"""Summarize thesis-reported results, not a new evaluation."""
import csv, statistics
from pathlib import Path
root = Path(__file__).resolve().parents[1]
with (root/'results/metrics.csv').open() as f: rows=list(csv.DictReader(f))
for model in sorted({r['model'] for r in rows}, key=lambda m: -statistics.mean(float(r['accuracy']) for r in rows if r['model']==m)):
    values=[float(r['accuracy']) for r in rows if r['model']==model]
    print(f'{model:20s} mean accuracy: {statistics.mean(values):.2f}%')
