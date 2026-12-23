"""v28 at a start on 2026-12-23 00:00: empty (0) or with its records started 30 or 60 days before; the account's positions."""
import pandas as pd, glob, sys, json
S="/tmp/claude-0/s/231149391540/scratchpad/t5/try/"
def L(n): 
    f=glob.glob(S+f"{n}_*.csv"); return pd.concat([pd.read_csv(x) for x in f]).set_index(["strategy","coin"]).sort_index(),len(f)
A,na=L(60); B,nb=L(30); print("strategies",na,nb)
d=(A.alloc.fillna(0)-B.alloc.fillna(0)).abs(); print("30 against 60 days: same position",(d<=0.005).sum(),"/",len(d),"max gap",d.max()); print(d[d>0.005])
T=538.0
for n,x in ((60,A),(30,B)):
    x["usd"]=x.alloc.fillna(0)*T*x.weight*x["mult"]/24; c=x.groupby("coin").usd.sum()
    print(n,"days: books holding",(x.alloc.abs()>1e-6).sum(),"/",len(x),"gross of books %.1f USD; by coin, net: gross %.1f, net %.1f USD (%.2f x the account)"%(x.usd.abs().sum(),c.abs().sum(),c.sum(),c.abs().sum()/T))
t=A.target.fillna(0); only=(A.alloc.abs()>1e-6)&(t.abs()<=1e-9); print("held by the holding time only (forecast 0):",only.sum(),"books, %.1f USD"%A.usd[only].abs().sum())
A.usd.groupby("coin").sum().round(2).to_csv(S+"../v28_positions_1223.csv"); print(A.usd.groupby("coin").sum().round(1).to_dict())
