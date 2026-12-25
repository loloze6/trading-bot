"""Dig 22: the reading code and the coins that stop, on made-up coins only.   VENV_PYTHON -W ignore own_part/test_read.py   Why this cannot leak: no real price."""
import sys,json;from pathlib import Path;sys.path.insert(0,str(Path(__file__).resolve().parent));import test as t, build as B, teach as K, read as R, numpy as np, pandas as pd
D=t.world(.05,60,"2020-01-01","2023-06-30",2)
for n in D['perp']: D['perp'][n].loc["2022-09-15":,"C07USDT"]=np.nan
D['hour']=D['perp']['close']*1.0
L=B.lists(D,60);X=B.panel(D,'perp',L);r_,c_,b,own,s=B.share(X);raw,y=B.targets(X,X['in']&b.notna(),b,s,5);P=X['real'];d=pd.Timestamp('2022-09-12');e=pd.Timestamp('2022-09-14')
hand=P.at[e,'C07USDT']/P.at[d,'C07USDT']-1-b.at[d,'C07USDT']*(P.loc[e]/P.loc[d]-1)[X['in'].loc[d]].mean();print('a stopped coin by hand',hand,raw.at[d,'C07USDT'],'its last day',raw.at[e,'C07USDT']);assert abs(hand-raw.at[d,'C07USDT'])<1e-12
bk={};T=B.rows(D,L,[],bk);print(bk['stops']);h1=T['hour 1']-T['y 1'];print('hour = close when the price is the close:',float(h1.abs().max()))
q=K.Q[K.Q<="2023-07-01"]
for h in (1,5):
    s,W,M=K.walk(T,h,quarters=q,keep=True);b=R.paper(T,s,h,bk);kk={2021:60,2022:60,2023:60,2024:60,2025:60,2026:60};n=R.need(b,h,kk);l=R.links(T,s,h);print(h,json.dumps(l["2022-26"]),json.dumps(n["2022-26"]));print('  link x root(60x365/h) =',round(l["2022-26"]["money"][0]*(60*365/h)**.5,2));print('  exchanged',R.exchanged(T,s,h,60));print('  sides',R.sides(T,s,h)["2022-26"]);sx=K.walk(T,h,1,quarters=q,whole=True)[0];print('  whole coins exchanged, taught',R.links(T,sx,h)["2022-26"])
sys.path.insert(0,str(B.F/'breadth'));import count as ct
o=bk['own'];x=o[(o.index.year==2022)].drop(columns=['C07USDT']);print('K a day, true about 59:',round(ct.K(x.to_numpy()),1))
