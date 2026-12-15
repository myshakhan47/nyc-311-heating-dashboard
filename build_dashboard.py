"""Embed checked aggregate data and generate a static overview for GitHub."""
from pathlib import Path
import csv,json
from PIL import Image,ImageDraw,ImageFont

p=Path(__file__).resolve().parent
audit=json.loads((p/'audit.json').read_text())
with (p/'311_month_borough.csv').open(newline='') as f:
    rows=[{'season':r['season'],'borough':r['borough'],'month':r['month'],'requests':int(r['requests']),'with':int(r['with_closed_date']),'without':int(r['without_closed_date'])} for r in csv.DictReader(f)]
assert len(rows)==audit['validated_group_count']==len({(r['season'],r['borough'],r['month']) for r in rows})
assert all(r['requests']==r['with']+r['without'] and min(r['with'],r['without'])>=0 for r in rows)
stats=[]
for s in audit['independent_totals']:
    q=[r for r in rows if r['season']==s['season']]
    n=sum(r['requests'] for r in q);c=sum(r['with'] for r in q)
    assert (n,c)==(s['requests'],s['closed_dates'])
    stats.append((s['season'],n,n-c))
html=(p/'dashboard-template.html').read_text().replace('__DATA__',json.dumps(rows,separators=(',',':'))).replace('__EXTRACT__',audit['extract_utc'][:10])
assert '__DATA__' not in html and '__EXTRACT__' not in html
(p/'dashboard.html').write_text(html)
ink='#193542';muted='#46606a';teal='#10766a';navy='#112938';mint='#a4ead6'
im=Image.new('RGB',(1100,830),'#edf5f1');d=ImageDraw.Draw(im)
def t(x,y,s,n,c=ink,b=False):
    f=ImageFont.truetype('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf',n)
    assert d.textlength(s,font=f)<1100-x-25,s
    d.text((x,y),s,font=f,fill=c)
d.rectangle((0,0,1100,232),fill=navy);t(54,43,'PUBLIC DATA  /  OPERATIONS ANALYTICS',22,mint,True)
t(54,94,'NYC 311: Heat & Hot Water',52,'white',True)
t(55,175,'Requests logged and closure-date coverage',27,'#d8f2eb')
t(55,266,'Heating seasons | October–May',33,ink,True)
t(55,314,'One request is not one outage.',23,muted)
for i,(season,n,missing) in enumerate(stats):
    y=370+i*130
    d.rounded_rectangle((39,y,1061,y+108),radius=21,fill='white')
    t(62,y+16,season.replace('-','–'),28,ink,True);t(62,y+61,f'{n:,} requests',27,teal,True)
    t(560,y+18,f'{missing:,} without a closure date',25,ink,True)
    t(560,y+62,f'{missing/n:.2%} of recorded requests',21,muted)
d.line((53,645,1048,645),fill='#afcac2',width=2)
t(55,670,'A closure date does not confirm a repair.',26,ink,True)
t(55,728,'NYC Open Data · HPD requests · Aggregate snapshot '+audit['extract_utc'][:10],19,muted)
im.save(p/'dashboard-preview.png',optimize=True)
print(stats)
