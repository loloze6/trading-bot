import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    H = 5
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            rng = (b["high"] - b["low"]) / c
            raw = rng / c.pct_change().rolling(20).std()
            r20 = c / c.shift(20) - 1
            ma20 = c.rolling(20).mean()
            dd20 = c / c.rolling(20).max() - 1
            fwd = c.shift(-H) / c - 1
            fwd10 = c.shift(-10) / c - 1
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            pos = b["postRebalance_current_allocation"]
            nxt = c.shift(-1) / c - 1
            df = pd.DataFrame(dict(coin=coin, w=w, day=pd.to_datetime(b["timestamp"]).dt.floor("D"),
                year=pd.to_datetime(b["timestamp"]).dt.year, raw=raw, r20=r20, above=(c > ma20),
                dd20=dd20, fwd=fwd, adj=fwd - drift[coin], fwd10=fwd10, reg=reg, pos=pos, nxt=nxt,
                pr=pos * nxt, off=np.arange(len(b)) % H))
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.reg & D.nxt.notna()].copy()

    def chain(sub_pr):
        x = R.assign(p=sub_pr).groupby(["w", "day"])["p"].mean().sort_index()
        v = np.cumprod(1 + x.values); pk = np.maximum.accumulate(v); mdd = (v / pk - 1).min()
        yr = v[-1] ** (365 / len(x)) - 1
        return pd.Series(dict(days=len(x), mean_bps=x.mean() * 1e4, sharpe=x.mean() / x.std() * np.sqrt(365),
                              yearly=yr, maxdd=mdd, calmar=yr / -mdd))
    V = {}
    V["base"] = chain(R.pr)
    V["only r20>0"] = chain(R.pr.where(R.r20 > 0, 0))
    V["only above ma20"] = chain(R.pr.where(R.above, 0))
    V["only dd20>-10%"] = chain(R.pr.where(R.dd20 > -0.10, 0))
    V["only dd20>-15%"] = chain(R.pr.where(R.dd20 > -0.15, 0))
    V["scale by r20>0 half else"] = chain(R.pr * np.where(R.r20 > 0, 1, 0.5))
    out["book variants on regime days"] = pd.DataFrame(V).T

    # gradient of range within states, all offsets of grid pooled per offset 0 and all offsets (overlapping, info)
    G = D[D.reg & D.fwd.notna() & D.raw.notna()].copy()
    def grad(g):
        g = g.copy()
        g["rq"] = pd.qcut(g.raw.rank(method="first"), 3, labels=["low", "mid", "high"])
        m = g.groupby("rq")["adj"].mean()
        hi = g[g.rq == "high"].adj; lo = g[g.rq == "low"].adj
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        return pd.Series(dict(n=len(g), all_adj=g.adj.mean(), low=m["low"], mid=m["mid"], high=m["high"], t_hi_lo=t))
    out["all offsets: gradient by r20 sign"] = G.groupby(G.r20 > 0).apply(grad)
    out["all offsets: gradient by above ma20"] = G.groupby(G.above).apply(grad)
    out["all offsets: gradient by dd20 bucket"] = G.groupby(pd.cut(G.dd20, [-1, -0.15, -0.07, 0.001])).apply(grad)
    out["grid off0: gradient by r20 sign"] = G[G.off == 0].groupby(G[G.off == 0].r20 > 0).apply(grad)
    out["all offsets: overall gradient"] = grad(G)
    G10 = G.dropna(subset=["fwd10"]).copy(); G10["adj"] = G10.fwd10
    out["all offsets: 10d raw fwd gradient"] = grad(G10)
    # deepest falls: chain of days, find worst 30-day stretch per window and state then
    x = R.groupby(["w", "day"]).agg(p=("pr", "mean"), r20=("r20", "mean"), dd20=("dd20", "mean"),
                                    pos=("pos", "mean"), nxt=("nxt", "mean"), raw=("raw", "mean")).reset_index()
    x["lossday"] = x.p < x.p.quantile(0.1)
    out["worst 10% book days vs rest"] = x.groupby("lossday")[["p", "r20", "dd20", "pos", "nxt", "raw"]].mean()
    out["book by window"] = x.groupby("w").agg(days=("p", "size"), p_bps=("p", lambda s: s.mean() * 1e4),
                                                 r20=("r20", "mean"), pos=("pos", "mean"))
    return out
