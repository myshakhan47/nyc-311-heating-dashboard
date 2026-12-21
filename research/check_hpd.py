"""Reconcile HPD fiscal-year actuals. Source and scope in research/README.md."""
from pathlib import Path
import csv

with Path(__file__).with_name('hpd_fy2026.csv').open() as source:
    rows = list(csv.DictReader(source))
if [int(r['fy']) for r in rows] != list(range(2022, 2027)):
    raise ValueError('Missing or unexpected fiscal year')
for r in rows:
    for metric in ('response', 'closed'):
        heat, other, total = [int(r[k+'_'+metric]) for k in ('heat','other','total')]
        if min(heat,other) < 0 or heat+other != total:
            raise ValueError((r['fy'],metric))
    share = 100*int(r['heat_response'])/int(r['total_response'])
    print(r['fy'], f'{share:.2f}% of emergency problems requiring response')
prior, latest = rows[-2:]
def change(field):
    return int(latest[field])-int(prior[field])
growth = change('heat_response')
print(f'{growth:,} additional heat/hot water problems')
print(f"{100*growth/change('total_response'):.2f}% of the net increase")
