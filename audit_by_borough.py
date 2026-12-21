"""Check published season totals and locate changes in missing dates."""
import csv
from collections import Counter
from pathlib import Path

totals = [Counter(), Counter()]
missing = [Counter(), Counter()]
with Path(__file__).with_name('311_month_borough.csv').open() as source:
    for row in csv.DictReader(source):
        i = ['2024-25', '2025-26'].index(row['season'])
        n = int(row['requests'])
        m = int(row['without_closed_date'])
        assert n == int(row['with_closed_date']) + m and 0 <= m <= n
        totals[i][row['borough']] += n
        missing[i][row['borough']] += m

assert [sum(c.values()) for c in totals] == [280427, 341824]
assert [sum(c.values()) for c in missing] == [4241, 11149]
print('Borough | Earlier share | Later share | Change in missing records')
for area in sorted(totals[0].keys() | totals[1].keys()):
    rates = [f'{m[area]/t[area]:.2%}' if t[area] else 'n/a'
             for t, m in zip(totals, missing)]
    print(area, *rates, missing[1][area]-missing[0][area], sep=' | ')
