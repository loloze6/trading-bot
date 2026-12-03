import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    H = 5
    rows = []
    drift = {}
    usual = {}
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr); usual[coin] = np.std(allr)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            rng = (b["high"] - b["low"]) / c
            raw = rng / sd20
            r5past = c / c.shift(5) - 1
            r20past = c / c.shift(20) - 1
            upday = (c > b["open"]).astype(int)
            clv = (c - b["low"]) / (b["high"] - b["low"])
            fwd = c.shift(-H) / c - 1
            ingrid = (np.arange(len(b)) % H) == 0
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            pos = b["postRebalance_current_allocation"]
            # daily position return
            pr = pos * (c.shift(-1) / c - 1)
            df = pd.DataFrame(dict(coin=coin, w=w, year=pd.to_datetime(b["timestamp"]).dt.year,
                raw=raw, fc=b["forecast"], r5past=r5past, r20past=r20past, up=upday, clv=clv,
                rng=rng, sd20=sd20, fwd=fwd, adj=fwd - drift[coin], grid=ingrid, reg=reg, pos=pos, pr=pr,
                nxt=c.shift(-1)/c-1))
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    G = D[D.grid & D.reg & D.fwd.notna() & D.raw.notna()].copy()
    G["rq"] = pd.qcut(G.raw.rank(method="first"), 3, labels=["low", "mid", "high"])
    def agg(g, col="adj"):
        x = g[col].dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                              mean_fwd=g.fwd.mean()))
    out["grid by raw tercile"] = G.groupby("rq").apply(agg)
    G["fq"] = pd.qcut(G.fc.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["grid by forecast tercile"] = G.groupby("fq").apply(agg)
    G["p5q"] = pd.qcut(G.r5past.rank(method="first"), 3, labels=["fell", "mid", "rose"])
    out["raw tercile x past5"] = G.groupby(["p5q", "rq"]).apply(agg)
    out["raw tercile x upday"] = G.groupby(["up", "rq"]).apply(agg)
    G["p20q"] = pd.qcut(G.r20past.rank(method="first"), 3, labels=["fell", "mid", "rose"])
    out["raw tercile x past20"] = G.groupby(["p20q", "rq"]).apply(agg)
    out["grid by year"] = G.groupby("year").apply(agg)
    out["grid by coin"] = G.groupby("coin").apply(agg)
    # book on regime days: daily, by forecast tercile of position
    R = D[D.reg & D.nxt.notna()].copy()
    R["fq"] = pd.qcut(R.fc.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["daily pos return by fc tercile (bps)"] = R.groupby("fq").agg(n=("pr", "size"), pr=("pr", lambda x: x.mean()*1e4), pos=("pos", "mean"), nxt=("nxt", lambda x: x.mean()*1e4))
    out["daily pos return by year (bps)"] = R.groupby("year").agg(n=("pr", "size"), pr=("pr", lambda x: x.mean()*1e4), nxt=("nxt", lambda x: x.mean()*1e4), pos=("pos","mean"))
    # worst days of position return: what preceded
    R["pq"] = pd.qcut(R.r20past.rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["daily pr by past20 quartile (bps)"] = R.groupby("pq").agg(n=("pr", "size"), pr=("pr", lambda x: x.mean()*1e4), sd=("pr", lambda x: x.std()*1e4), nxt=("nxt", lambda x: x.mean()*1e4), r20=("r20past","mean"))
    # drawdowns of book per window from days
    dd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            v = d["book_value"].values
            if len(v) < 2: continue
            peak = np.maximum.accumulate(v); ddv = v / peak - 1
            i = ddv.argmin()
            dd.append(dict(coin=coin, w=w, maxdd=ddv.min(), ret=v[-1]/v[0]-1, days=len(v)))
    out["per window book maxdd"] = pd.DataFrame(dd).sort_values("maxdd").head(20)
    return out
