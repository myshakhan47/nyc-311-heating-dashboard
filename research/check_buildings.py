"""Validate published building counts and calculate concentration bounds.
Source and definitions in README.md, Historical building concentration.
"""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent
with (root/'historical.csv').open() as f:
    totals = {r['season']: r for r in csv.DictReader(f)}
with (root/'building_counts.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len(totals) == 5 and {r['season'] for r in rows} == totals.keys()
for row in rows:
    season = row['season']
    count = int(totals[season]['buildings_with_complaints'])
    complaints = int(totals[season]['complaints'])
    bins = [int(row[k]) for k in ('one_to_five','six_to_ten','eleven_to_twenty','over_twenty')]
    assert min(bins) >= 0 and sum(bins) == count
    assert sum(a*b for a,b in zip(bins,[1,6,11,21])) <= complaints
    print(season, f'{bins[-1]/count:.2%} of reporting buildings, at least',
          21*bins[-1], f'complaints ({21*bins[-1]/complaints:.2%} rounded)')
