"""Leave one matched month or borough out and recompute both denominators."""
from pathlib import Path
import csv

root = Path(__file__).resolve().parent
with (root/'matched.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len({(r['borough'],r['calendar_month']) for r in rows}) == len(rows) == 40

def estimate(group):
    n = sum(int(r['prior_n']) for r in group)
    m = sum(int(r['recent_n']) for r in group)
    old = 100 * sum(int(r['prior_missing']) for r in group) / n
    new = 100 * sum(int(r['recent_missing']) for r in group) / m
    adj = 100 * sum(int(r['prior_n']) * int(r['recent_missing']) /
                    int(r['recent_n']) for r in group) / n
    return [n, m, *[round(x, 4) for x in (old, new, adj, adj-old)]]

with (root/'sensitivity.csv').open('w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['excluded_dimension','excluded_value','prior_n','recent_n',
                  'prior_pct','recent_pct','adjusted_pct','adjusted_gap_pp'])
    out.writerow(['none','none',*estimate(rows)])
    for field in ['calendar_month','borough']:
        for value in dict.fromkeys(r[field] for r in rows):
            kept = [r for r in rows if r[field] != value]
            assert len(kept) == (35 if field=='calendar_month' else 32)
            out.writerow([field,value,*estimate(kept)])
    for area in dict.fromkeys(r['borough'] for r in rows):
        for month in dict.fromkeys(r['calendar_month'] for r in rows):
            kept = [r for r in rows if r['borough'] != area and r['calendar_month'] != month]
            assert len(kept)==28
            out.writerow(['both',area+'-'+month,*estimate(kept)])
