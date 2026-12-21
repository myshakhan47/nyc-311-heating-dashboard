"""Direct standardization of closure-date missingness. Python 3, standard library."""
import csv
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent
db = sqlite3.connect(':memory:')
db.execute("""CREATE TABLE requests(
    season TEXT, month TEXT, borough TEXT, requests INTEGER CHECK(requests>0),
    with_closed_date INTEGER CHECK(with_closed_date>=0),
    without_closed_date INTEGER CHECK(without_closed_date>=0),
    PRIMARY KEY(month, borough),
    CHECK(requests=with_closed_date+without_closed_date))""")
with (root.parent/'311_month_borough.csv').open() as f:
    rows = csv.reader(f)
    next(rows)
    db.executemany('INSERT INTO requests VALUES(?,?,?,?,?,?)',rows)
q = db.execute((root/'matched.sql').read_text())
pairs = q.fetchall()
assert len(pairs)==40 and len({r[:2] for r in pairs})==40
with (root/'matched.csv').open('w', newline='') as out:
    writer = csv.writer(out)
    writer.writerow([h[0] for h in q.description])
    writer.writerows(pairs)

def report(group):
    a,b,x,y,expected = [sum(col) for col in list(zip(*group))[2:]]
    print(f'{a:,} to {b:,} requests | {x/a:.3%} to {y/b:.3%} | adjusted {expected/a:.3%}')
    return a,b,x,y

assert report(pairs)==(280426,341823,4241,11149)
report([r for r in pairs if r[0]!='Bronx'])
print('Cells with increases',sum(x*b < y*a for _,_,a,b,x,y,_ in pairs))
with (root/'historical.csv').open() as f:
    for row in csv.DictReader(f):
        n = int(row['complaints'])
        buildings = int(row['buildings_with_complaints'])
        assert n >= buildings > 0 and int(row['violations']) >= int(row['buildings_with_violations']) > 0
        print(row['season'],round(n/buildings,2),'complaints per reporting building')
