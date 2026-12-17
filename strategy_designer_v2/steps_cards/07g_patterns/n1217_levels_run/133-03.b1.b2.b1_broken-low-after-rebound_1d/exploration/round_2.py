def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; lo = b["low"].values; hi = b["high"].values
            n = len(b)
            sl = np.zeros(n, bool); sh = np.zeros(n, bool)
            for i in range(2, n-2):
                if lo[i] == lo[i-2:i+3].min(): sl[i] = True
                if hi[i] == hi[i-2:i+3].max(): sh[i] = True
            r1 = pd.Series(c).pct_change()
            vol60 = r1.rolling(60, min_periods=40).std().values
            r20 = pd.Series(c).pct_change(20).values
            r10 = pd.Series(c).pct_change(10).values
            for t in range(0, n-H, H):
                bl = np.nan; bh = np.nan; ul = np.nan; uh = np.nan
                if t >= 92:
                    il = [i for i in range(t-90, t-1) if sl[i]]
                    ih = [i for i in range(t-90, t-1) if sh[i]]
                    L = lo[il]; Hh = hi[ih]
                    a = L[L >= c[t]]
                    bl = 0 if len(a)==0 else np.sum(np.abs(L/a.min()-1) <= 0.02)
                    bb = Hh[Hh <= c[t]]
                    bh = 0 if len(bb)==0 else np.sum(np.abs(Hh/bb.max()-1) <= 0.02)
                    ab = Hh[Hh >= c[t]]
                    uh = 0 if len(ab)==0 else np.sum(np.abs(Hh/ab.min()-1) <= 0.02)
                    be = L[L <= c[t]]
                    ul = 0 if len(be)==0 else np.sum(np.abs(L/be.max()-1) <= 0.02)
                rows.append(dict(coin=coin, w=w, day=pd.Timestamp(b["timestamp"].iloc[t]).normalize(),
                    fwd=c[t+H]/c[t]-1, trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                    bl=bl, bh=bh, uh=uh, ul=ul, r20=r20[t], r10=r10[t], v=vol60[t]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["exs"] = df["ex"] / (df["v"]*np.sqrt(H))
    def ct(x, d):
        s = pd.DataFrame({"x": x.values - 0, "d": d.values}).dropna()
        if len(s) < 3: return np.nan, len(s), 0
        m = s.x.mean()
        g = (s.x - m).groupby(s.d).sum()
        D = len(g)
        se = np.sqrt((g**2).sum() * D/(D-1)) / len(s)
        return m/se, len(s), D
    def summ(g):
        t, n, D = ct(g["ex"], g["day"])
        return pd.Series(dict(n=n, days=D, mean=g["ex"].mean(), t=t))
    out = {}
    for k in ["bl", "bh", "uh", "ul"]:
        d = df.dropna(subset=[k]).copy()
        d["b"] = pd.cut(d[k], [-1, 0, 1, 2, 3, 100])
        out["count " + k] = d.groupby("b").apply(summ)
    # graded slope tests
    for k in ["bl", "bh", "r20", "r10"]:
        d = df.dropna(subset=[k, "exs"])
        x = d[k] - d[k].mean()
        out["corr exs~" + k] = pd.Series(dict(rho=np.corrcoef(d[k], d["exs"])[0,1], n=len(d)))
    d = df.dropna(subset=["r20"]).copy()
    d["q"] = d.groupby("coin")["r20"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["r20 q by trend"] = d.groupby(["trend", "q"]).apply(summ)
    out["r20 q by agit"] = d.groupby(["agit", "q"]).apply(summ)
    out["r20 q by window-half"] = d.assign(h=d.w.str[1:].astype(int) > 12).groupby(["h", "q"]).apply(summ)
    out["calm regimes by window-half"] = df[df.agit == "calm"].assign(h=df.w.str[1:].astype(int) > 12).groupby(["trend", "h"]).apply(summ)
    cc = df[(df.agit == "calm") & (df.trend.isin(["choppy", "falling"]))].dropna(subset=["r20"]).copy()
    cc["q"] = pd.qcut(cc["r20"].rank(method="first"), 3, labels=False)
    out["choppy/falling calm by r20 tercile"] = cc.groupby(["trend", "q"]).apply(summ)
    out["calm by coin"] = df[df.agit == "calm"].groupby("coin").apply(summ)
    return out
