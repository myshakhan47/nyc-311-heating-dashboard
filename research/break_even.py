"""Exploratory break-even calculation. See DUPLICATES.md for assumptions."""
import csv
import json
from pathlib import Path
from collections import Counter
from fractions import Fraction

root = Path(__file__).resolve().parents[1]
audit = json.loads((root/'audit.json').read_text())
counts = Counter()
seen = set()
with (root/'311_month_borough.csv').open() as f:
    for row in csv.DictReader(f):
        key = row['season'], row['month'], row['borough']
        n, d, m = (int(row[k]) for k in ('requests','with_closed_date','without_closed_date'))
        if key in seen or n != d + m or min(m,d) < 0:
            raise ValueError(key)
        seen.add(key)
        counts[key[0], 'dated'] += d
        counts[key[0], 'missing'] += m

odds = []
for season in audit['independent_totals']:
    label = season['season']
    d, m = counts[label,'dated'], counts[label,'missing']
    if (d+m,d) != (season['requests'],season['closed_dates']):
        raise ValueError(label)
    odds.append(Fraction(m,d))
    print(label, m, d, f'{m/(m+d):.4%}')
if len(seen) != audit['validated_group_count'] or len(odds) != 2:
    raise ValueError('Expected two audited seasons')
threshold = odds[1]/odds[0]
print(f'Break-even ratio: {float(threshold):.6f}')
for factor in [1, 2, threshold, 3]:
    adjusted = odds[1]/factor
    print(f'{float(factor):.4f}', f'{float(adjusted/(1+adjusted)):.4%}')
