def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    bookrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            fwd = c.shift(-H) / c - 1
            rec2 = (c / c.shift(2) - 1) / sd
            n = len(b)
            for t in range(n):
                rows.append(dict(coin=coin, w=w, pos=t, cell=t // H, z=z.iloc[t],
                                 zlag2=z.shift(2).iloc[t], rec2=rec2.iloc[t],
                                 r1=r.iloc[t], ret3=(c.iloc[t]/c.iloc[t-3]-1) if t>=3 else np.nan,
                                 sd=sd.iloc[t], fwd=fwd.iloc[t],
                                 trend=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t],
                                 wd=pd.Timestamp(b["timestamp"].iloc[t]).weekday(),
                                 alloc=b["postRebalance_current_allocation"].iloc[t]))
    d = pd.DataFrame(rows)
    # normal drift per coin over all windows (grid samples)
    grid = d[(d.pos % H == 0)].dropna(subset=["fwd"])
    drift = grid.groupby("coin")["fwd"].mean()
    usual = grid.groupby("coin")["fwd"].std()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    d["exs"] = d["ex"] / d["coin"].map(usual)
    out = {}
    def summ(sub, key):
        sub = sub.dropna(subset=["ex"]).sort_values("pos").groupby(["coin", "w", "cell"]).head(1)
        g = sub.groupby(key)["ex"]
        res = pd.DataFrame({"n": g.size(), "mean_ex": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.size()))})
        return res.round(4)
    # 1) after sharp fall 2 days ago, by agitation x recovery bin
    ev = d[d.zlag2 <= -2].copy()
    ev["recbin"] = pd.cut(ev.rec2, [-99, -1, 0, 1, 99], labels=["slide<-1", "slide-1..0", "rebound0..1", "rebound>1"])
    out["sharpfall_by_ag_recbin"] = summ(ev, ["ag", "recbin"])
    out["sharpfall_by_trend_recbin"] = summ(ev, ["trend", "recbin"])
    # 2) two-day slide without sharp fall (control), calm
    ctrl = d[(d.zlag2 > -1) & (d.rec2 < -1)]
    out["slide_noSharp_by_ag"] = summ(ctrl, ["ag"])
    # 3) after one-day z bins, by agitation (all bars)
    d["zbin"] = pd.cut(d.z, [-99, -3, -2, -1, 1, 2, 3, 99])
    out["fwd_by_zbin_ag"] = summ(d, ["ag", "zbin"])
    out["fwd_by_zbin_trend"] = summ(d, ["trend", "zbin"])
    # 4) vol level: sd quintile per coin
    d["sdq"] = d.groupby("coin")["sd"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["fwd_by_sdq"] = summ(d, ["sdq"])
    # 5) weekday of daily returns
    g = d.dropna(subset=["r1"]).groupby("wd")["r1"]
    out["daily_ret_by_weekday"] = pd.DataFrame({"n": g.size(), "mean": g.mean(), "t": g.mean()/(g.std()/np.sqrt(g.size()))}).round(5)
    # 6) regime x 10d forward
    out["fwd_by_regime"] = summ(d, ["trend", "ag"])
    return out
