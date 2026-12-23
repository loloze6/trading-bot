import sys, os, inspect, json; B="/tmp/claude-0/s/231149391540/scratchpad/v28/trading-bot"; sys.path.insert(0,B); os.chdir(B)
import pandas as pd, numpy as np
import live.proof.portfolio_proof as pp
src=inspect.getsource(pp.p3).replace("    j = pd.concat(out)\n","    return pd.concat(out), gross, info\n"); ns=dict(vars(pp)); exec(src,ns)
R="live_runs/stage5_mock_v28"; P=json.load(open(R+"/portfolio.json")); j,gross,info=ns["p3"](R,P)
j["res"]=j.account_gross-j.rounding-j.rule6_gross; w=j.reindex(j.res.abs().sort_values(ascending=False).index); print((w[["account_gross","rule6_gross","rounding","res"]]*100).head(6).round(5)); print("days above 0.01%:",(j.res.abs()>1e-4).sum())
D=w.index[0]; acc=pd.read_csv(R+"/session_01/account.csv",parse_dates=["hour"]).drop_duplicates("hour",keep="last").set_index("hour").total
print("usd",w.res.iloc[0]*acc[D])
c=pd.read_csv(R+"/session_01/coins.csv"); c["hour"]=pd.to_datetime(c.hour,format="ISO8601"); x=c[(c.hour>D)&(c.hour<=D+pd.Timedelta(days=1))&(c.order!=0)]; print(x[["hour","coin","order","price","fee","mark"] if "mark" in x else [k for k in x.columns]].assign(usd=lambda q:q.order*q.price).sort_values("usd",key=abs,ascending=False).head(8).to_string())
print(c.columns.tolist(), os.listdir(R+"/session_01"))
