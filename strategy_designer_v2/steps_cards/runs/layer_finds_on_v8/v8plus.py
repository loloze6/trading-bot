import sys,json
from pathlib import Path
import numpy as np,pandas as pd
C=Path.cwd()
for p in("reasoning/judge/helper","orchestration/combine/helper","common","orchestration/forward_record/helper"): sys.path.insert(0,str(C/p))
import portfolio_book as pb, judge as J, update as up
B=pb.Book(538.0,pb.LIVE); w0=dict(B.weights); keys=list(w0)
cand="v8coins_direction_run__134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d"
def sized(w):
    f=B.version_factors(w,None); V=B.at_factors(f["coin_factor"],f["correlation_factor"]); V.m=V.m*(pb.ACCEPTED/(2*f["worst_fall_at_the_factors"])/B.file["size"]); return V
V0=sized(w0); base=V0.daily(w0)
J.join_candidate(B,cand); w1=J.weights(up.cells(B.rows,keys+[cand]),keys+[cand],B.rows,B.file["research_version"])
V1=sized(w1); new=V1.daily(w1)
yr=lambda x:(100*((1+x).groupby(x.index.year).prod()-1)).round(1)
print(pd.DataFrame({"v8":yr(base),"v8+1":yr(new)}).T.to_string())
wk=pd.Series(new-base).dropna(); print("days",len(wk),"corr",round(base.corr(new),3))
cont={}
for k in w1:
    x=V1.daily({k:w1[k]}); cont[pb.short(k)]={"2016-21":x[:"2021"].sum()/6,"2023-24":x["2023":"2024"].sum()/2,"2022":x["2022":"2022"].sum(),"2025-Aug26":x["2025":].sum()/1.67}
print((100*pd.DataFrame(cont).T).round(1).sort_values("2025-Aug26").to_string())
