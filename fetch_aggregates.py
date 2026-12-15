"""Pull public NYC 311 aggregates only, with an independent total check."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
import csv, json
ROOT=Path(__file__).resolve().parent
URL='https://data.cityofnewyork.us/resource/erm2-nwe9.json'
SEASONS=[('2024-25','2024-10-01','2025-06-01'),('2025-26','2025-10-01','2026-06-01')]
def base(start,end):
    return f"agency='HPD' AND upper(complaint_type)='HEAT/HOT WATER' AND created_date >= '{start}T00:00:00' AND created_date < '{end}T00:00:00'"
def fetch(q):
    with urlopen(URL+'?'+urlencode(q),timeout=45) as response:
        body=json.load(response)
    assert isinstance(body,list)
    return body
def load(spec):
    season,start,end=spec
    w=base(start,end)
    count='count(*) as requests,count(closed_date) as closed_dates'
    dims='date_trunc_ym(created_date),borough'
    grouped=fetch({'$where':w,'$select':'date_trunc_ym(created_date) as month,borough,'+count,'$group':dims,'$order':dims,'$limit':'1000'})
    total=fetch({'$where':w,'$select':count})[0]
    rows=[]
    for r in grouped:
        n,c=int(r['requests']),int(r['closed_dates'])
        month=r['month'][:10]
        borough=(r.get('borough') or '').strip().title()
        if borough not in ['Bronx','Brooklyn','Manhattan','Queens','Staten Island']: borough='Unspecified'
        assert start<=month<end and 0<=c<=n
        rows.append((season,month,borough,n,c,n-c))
    assert sum(x[3] for x in rows)==int(total['requests'])
    assert sum(x[4] for x in rows)==int(total['closed_dates'])
    assert len({x[1] for x in rows})==8
    return rows, {'season':season,'start_inclusive':start,'end_exclusive':end,**{k:int(v) for k,v in total.items()}}
def main():
    with ThreadPoolExecutor() as p: batches=list(p.map(load,SEASONS))
    grouped={}
    for rows,_ in batches:
        for s,m,b,n,c,missing in rows:
            a=grouped.setdefault((s,m,b),[0,0,0]);a[0]+=n;a[1]+=c;a[2]+=missing
    with (ROOT/'311_month_borough.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['season','month','borough','requests','with_closed_date','without_closed_date'])
        for k,v in sorted(grouped.items()):w.writerow([*k,*v])
    audit={'dataset':'erm2-nwe9','extract_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),'aggregation':'Month of creation and borough; no individual records downloaded.','validated_group_count':len(grouped),'independent_totals':[t for rows,t in batches]}
    (ROOT/'audit.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(audit)
if __name__=='__main__':main()
