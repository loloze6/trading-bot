"""Added after later.py: is the link of the past Sharpe with the later one only the cost, which lasts? Before costs on both sides, daily books alone, one a family; errors by family only (months: later.md).   VENV_PYTHON later/past.py   -> past.json"""
import sys; sys.argv=['later.py','x']
from later import *
O={}
for kind in ('common','own'):
    for D in DATES[:1]+DATES[2:3]:
        R=[]
        for k,o in load(kind):
            s=o['s']; a,b=s[:D],s[pd.Timestamp(D)+pd.Timedelta('1D'):'2026-08-31']
            if len(a)<365 or len(b)<250: continue
            R.append({'f':fam(k),'pg':sh(a.g),'pn':sh(a.n),'lg':sh(b.g),'ln':sh(b.n),'cost':float((a.g-a.n).mean()),'ans':o['answer']=='confirmed','bar':k.rsplit('_',1)[1]})
        d=pd.DataFrame(R).dropna(); rg=np.random.default_rng(0); fs=[g for _,g in d.groupby('f')]
        def e(x,y,q=None):
            v=[]; 
            for _ in range(200): z=pd.concat([fs[i] for i in rg.integers(0,len(fs),len(fs))]); v.append(z[x].corr(z[y],method='spearman'))
            return [round(float(d[x].corr(d[y],method='spearman')),2),round(float(np.std(v)),2)]
        c=d[d.bar=='1d']; O[f'{kind} {D[:4]}']={'books':len(d),'net past, net later':e('pn','ln'),'before costs, both':e('pg','lg'),'daily only, before costs':[len(c),round(float(c.pg.corr(c.lg,method='spearman')),2)],'one a family (average), before costs':[d.f.nunique(),round(float(d.groupby('f').pg.mean().corr(d.groupby('f').lg.mean(),method='spearman')),2)],'thirds by past net: later net':d.groupby(pd.qcut(d.pn,3,labels=['low','mid','high'])).ln.mean().round(2).to_dict()}
print(json.dumps(O,indent=0)); (L/'past.json').write_text(json.dumps(O,indent=1)+'\n')
