"""Dig 21: how many stocks left the S&P 500 (Wikipedia page saved as wiki.html beside this file), by reason, and whether the free price page still has their last days. Dates and reasons only, no gain read."""
import re,html,json,time,urllib.request as u,urllib.error,datetime as dt
from collections import Counter
s=open('wiki.html').read();t=re.findall(r'(?s)<table.*?</table>',s);t=[x for x in t if "emoved" in x and "eason" in x][0]
c=lambda x:re.sub(r'\[.*?\]','',html.unescape(re.sub(r'<[^>]+>','',x))).strip();R=[]
for r in re.findall(r'(?s)<tr.*?</tr>',t):
    d=[c(x) for x in re.findall(r'(?s)<t[dh].*?</t[dh]>',r)]
    if len(d)>=6:
        try: R.append((dt.datetime.strptime(d[0],'%B %d, %Y').date(),d[3],d[4],d[5]))
        except ValueError: pass
R=[r for r in R if r[1] and dt.date(2018,1,1)<=r[0]<=dt.date(2026,8,31)];print('removed 2018-01 to 2026-08:',len(R),sorted(Counter(r[0].year for r in R).items()))
k=lambda x:'bought/merged' if re.search(r'acqui|merg|bought|private|taken|purchas',x,re.I) else 'bankrupt/failed' if re.search(r'bankrup|receiver|FDIC|fail|insolv',x,re.I) else 'spin-off' if re.search('spun|spin',x,re.I) else 'too small now' if re.search('market cap',x,re.I) else 'other'
print(Counter(k(r[3]) for r in R));O=Counter();miss=Counter();names=[]
for d,sym,n,why in R:
    a=int(dt.datetime.combine(d-dt.timedelta(days=60),dt.time()).timestamp());b=int(dt.datetime.combine(d-dt.timedelta(days=5),dt.time()).timestamp())
    try:
        j=json.load(u.urlopen(u.Request(f'https://query1.finance.yahoo.com/v8/finance/chart/{sym.replace(".","-")}?period1={a}&period2={b}&interval=1d',headers={'User-Agent':'research-client'}),timeout=15))['chart']['result'][0];ok='has days' if len(j.get('timestamp') or [])>25 else 'no days'
    except urllib.error.HTTPError as e: ok='no days' if e.code in(400,404) else f'http {e.code}'
    except Exception as e: ok='error'
    O[(k(why),ok)]+=1
    if ok=='no days' and k(why)!='bought/merged': names.append((str(d),sym,why[:50]))
    time.sleep(.35)
print(O);print(names[:20])
