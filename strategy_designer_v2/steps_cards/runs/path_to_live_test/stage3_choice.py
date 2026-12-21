import sys,json
from pathlib import Path
import numpy as np,pandas as pd
C=Path.cwd(); S=sys.argv[1]; v=sys.argv[2]
sys.path.insert(0,str(C/"common")); sys.path.insert(0,str(C/"orchestration/combine/helper"))
import portfolio_book as pb
B=pb.Book(538.0, pb.LIVE if v=="v8" else S+f"/{v}_live/portfolio.json")
F=["XLM","SOL","UNI","LINK","SHIB"]; n=B.R.notna().groupby(B.coin).any(); w=pd.Series(B.weights)
full=[k for k in n.columns if n.loc[F,k].all()]; print(v,"strategies with a record on all five:",len(full),"of",n.shape[1],"weight %.0f%%"%(100*w[full].sum()/w.sum()),"| on the 19 others, missing pairs:",int((~n.drop(F)).sum().sum()),"| missing on the five:",int((~n.loc[F]).sum().sum()))
x=B.daily(); print(v,"24 coins",pb.measures(x),"| from 2022",pb.measures(x["2022":]))
b=(~n).sum(); print(b[b>0].rename(lambda k:pb.short(k)).sort_values().to_dict())
keep=~np.isin(B.coin,F)
for a in("m","engine","coin"): setattr(B,a,getattr(B,a)[keep])
for a in("R","P","T","unit"): setattr(B,a,getattr(B,a)[keep])
B.money=538/19; B.m=B.m
x=B.daily(); print(v,"19 coins",pb.measures(x),"| from 2022",pb.measures(x["2022":]))
