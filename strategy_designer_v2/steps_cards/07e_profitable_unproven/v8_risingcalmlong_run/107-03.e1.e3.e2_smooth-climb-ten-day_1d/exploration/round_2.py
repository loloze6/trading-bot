import numpy as np, pandas as pd
from scipy import stats

def clustered_t(df, xcols, ycol, gcol):
    X = np.column_stack([np.ones(len(df))] + [df[c].values for c in xcols])
    y = df[ycol].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta
    XtX_inv = np.linalg.inv(X.T @ X)
    meat = np.zeros((X.shape[1], X.shape[1]))
    groups = df[gcol].values
    G = 0
    for g in np.unique(groups):
        m = groups == g
        s = X[m].T @ e[m]
        meat += np.outer(s, s); G += 1
    V = XtX_inv @ meat @ XtX_inv * G/(G-1)
    return beta, beta/np.sqrt(np.diag(V))

def explore(data):
    out = {}
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1)/b["close"] - 1
            b["bk1"] = b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["rc"] = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            for h in [1,3,5,10]:
                b[f"f{h}"] = b["close"].shift(-h)/b["close"] - 1
            b["idx"] = np.arange(len(b)); b["coin"]=c; b["win"]=w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fc"] = b["forecast"]
            b["raw"] = b["debug_info.components.scaled_rise.last_history_value"]
            r20 = b["close"]/b["close"].shift(20)-1
            b["r20"] = r20
            b["r5"] = b["close"]/b["close"].shift(5)-1
            b["r60"] = b["close"]/b["close"].shift(60)-1
            b["upshare20"] = (b["close"].diff()>0).astype(float).rolling(20).mean()
            b["dd20"] = b["close"]/b["close"].rolling(20).max()-1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {h: B.groupby("coin")[f"f{h}"].mean() for h in [1,3,5,10]}
    res=[]; 
    for h in [1,3,5,10]:
        G = B[(B.idx%h==0)&B.rc&B[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"]-G.coin.map(drift[h])
        G["on"] = (G.fc>0).astype(float)
        bo, to = clustered_t(G, ["on"], "ex", "day")
        Gr = G[G.raw.notna()]
        br, tr = clustered_t(Gr, ["raw"], "ex", "day")
        Gd = G[G.dd20.notna()]
        bd, td = clustered_t(Gd, ["dd20"], "ex", "day")
        Gu = G[G.upshare20.notna()&G.r20.notna()]
        bu, tu = clustered_t(Gu, ["upshare20","r20"], "ex", "day")
        G5 = G[G.r5.notna()]
        b5, t5 = clustered_t(G5, ["r5"], "ex", "day")
        res.append({"h":h,"n":len(G),"days":G.day.nunique(),"on-off %":bo[1]*100,"on t":to[1],
                    "raw slope t":tr[1],"dd20 slope %/1":bd[1]*100,"dd20 t":td[1],
                    "upshare t|r20":tu[1],"r20 t|up":tu[2],"r5 t":t5[1]})
    out["horizons clustered"] = pd.DataFrame(res)
    G = B[(B.idx%5==0)&B.rc&B.f5.notna()].copy()
    G["ex"]=G.f5-G.coin.map(drift[5]); G["on"]=G.fc>0
    out["h5 raw quintiles ex%"] = G[G.raw.notna()].groupby(pd.qcut(G.raw,5,labels=False,duplicates="drop"))["ex"].agg(["size","mean"]).assign(mean=lambda d:d["mean"]*100)
    out["h5 r20 quintiles ex%"] = G[G.r20.notna()].groupby(pd.qcut(G.r20,5,labels=False,duplicates="drop"))["ex"].agg(["size","mean"]).assign(mean=lambda d:d["mean"]*100)
    out["h5 dd20 quintiles ex%"] = G[G.dd20.notna()].groupby(pd.qcut(G.dd20,5,labels=False,duplicates="drop"))["ex"].agg(["size","mean"]).assign(mean=lambda d:d["mean"]*100)
    out["h5 on/off by year ex%"] = G.pivot_table(index="year",columns="on",values="ex",aggfunc=["mean","size"])
    out["h5 on/off by coin ex%"] = G.pivot_table(index="coin",columns="on",values="ex",aggfunc=["mean","size"])
    # book robustness
    R = B[B.rc & B.bk1.notna()].copy()
    D = R.groupby("day").agg(book=("bk1","mean"),hold=("ret1","mean"))
    s = {}
    for lab, DD in [("all",D),("drop top10 days",D.drop(D.book.nlargest(10).index))]:
        s[lab+" sharpe"] = DD.book.mean()/DD.book.std()*np.sqrt(365)
    RnB = R[R.coin!="BTCUSD"].groupby("day").bk1.mean()
    s["no BTC sharpe"] = RnB.mean()/RnB.std()*np.sqrt(365)
    Rn20 = R[R.year!=2020].groupby("day").agg(b=("bk1","mean"),h=("ret1","mean"))
    s["no 2020 sharpe book"] = Rn20.b.mean()/Rn20.b.std()*np.sqrt(365)
    s["no 2020 sharpe hold"] = Rn20.h.mean()/Rn20.h.std()*np.sqrt(365)
    # book return on days in position vs out
    R["inpos"] = R.pos.abs()>1e-6
    s["coin ret bps in pos"] = R[R.inpos].ret1.mean()*1e4
    s["coin ret bps out"] = R[~R.inpos].ret1.mean()*1e4
    s["share days in pos"] = R.inpos.mean()
    out["robust"] = pd.Series(s)
    return out
