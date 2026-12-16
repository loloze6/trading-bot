import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); r = c.pct_change()
            v = b["volume"].astype(float); up = (r > 0).astype(float)
            b["upvol10"] = (v*up).rolling(10).sum()/v.rolling(10).sum()
            b["upvol20"] = (v*up).rolling(20).sum()/v.rolling(20).sum()
            b["updays10"] = up.rolling(10).mean()
            b["updays20"] = up.rolling(20).mean()
            b["ret10p"] = c/c.shift(10)-1
            b["ret20p"] = c/c.shift(20)-1
            b["q20"] = r.rolling(20).std()
            for h in (3,5,10):
                b[f"f{h}"] = c.shift(-h)/c-1
            b["coin"]=coin; b["win"]=w; b["wn"]=int(w[1:]); b["pos"]=np.arange(len(b))
            b["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            rows.append(b)
    d = pd.concat(rows)
    out = {}
    res = []
    for h in (3,5,10):
        g = d[d["pos"]%h==0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"]-g["coin"].map(drift)
        for lb in (10,20):
            gr = g[g["inreg"]].dropna(subset=["ex",f"upvol{lb}",f"updays{lb}",f"ret{lb}p","q20"])
            X = np.column_stack([np.ones(len(gr)), gr[f"upvol{lb}"], gr[f"updays{lb}"], gr[f"ret{lb}p"], gr["q20"]])
            y = gr["ex"].values
            beta, *_ = np.linalg.lstsq(X,y,rcond=None)
            e = y-X@beta; s2 = e@e/(len(y)-X.shape[1])
            se = np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
            res.append({"h":h,"lb":lb,"n":len(gr),"b_upvol":beta[1],"t_upvol":beta[1]/se[1],"t_updays":beta[2]/se[2],"t_ret":beta[3]/se[3],"t_q20":beta[4]/se[4]})
            # lean = upvol - updays, simple
            gr = gr.assign(lean=gr[f"upvol{lb}"]-gr[f"updays{lb}"])
            lr = stats.linregress(gr["lean"], gr["ex"])
            hi = gr[gr["wn"]<=9]; lo = gr[gr["wn"]>9]
            th = stats.linregress(hi["lean"],hi["ex"]) if len(hi)>10 else None
            tl = stats.linregress(lo["lean"],lo["ex"]) if len(lo)>10 else None
            res[-1].update({"t_lean":lr.slope/lr.stderr,"n_w1_9":len(hi),"t_lean_w1_9":(th.slope/th.stderr) if th else np.nan,"n_w10_18":len(lo),"t_lean_w10_18":(tl.slope/tl.stderr) if tl else np.nan})
            if h==5 and lb==10:
                gr["lq"]=pd.qcut(gr["lean"],4,labels=False)
                out["lean10 quartiles h5"]=gr.groupby("lq")["ex"].agg(["count","mean","std"])
                out["lean10 by coin h5"]=gr.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"corr":np.corrcoef(s["lean"],s["ex"])[0,1] if len(s)>5 else np.nan}))
                # down-lean side: fall frequency
                gr["neg"]=(gr["ex"]<0).astype(float)
                out["fall share by lean quart h5"]=gr.groupby("lq")["neg"].mean()
    out["multi"]=pd.DataFrame(res)
    return out
