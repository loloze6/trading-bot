import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            r = pd.Series(c).pct_change().values
            n = len(b)
            for h in (7, 14, 28):
                for i in range(0, n - h, h):
                    ret28 = np.nan; share = np.nan
                    if i >= 28:
                        ret28 = c[i] / c[i-28] - 1
                        d = r[i-27:i+1]
                        L = np.sort(-d[d < 0])[::-1]
                        if len(L) and L.sum() > 0:
                            share = L[3:].sum() / L.sum()
                    rows.append((coin, w, h, c[i+h]/c[i]-1, b["forecast"].iloc[i], ret28, share,
                                 str(b["timestamp"].iloc[i])[:10], b["regime_trend"].iloc[i],
                                 b["regime_agitation"].iloc[i], pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows, columns=["coin","w","h","fwd","f","ret28","share","ts","trend","agit","year"])
    df["ex"] = df["fwd"] - df.groupby(["coin","h"])["fwd"].transform("mean")
    out = {}

    def ct(s, x, y):
        s = s.dropna(subset=[x, y])
        if len(s) < 20: return [np.nan, np.nan, len(s), 0]
        X = np.column_stack([np.ones(len(s)), s[x].values]); yv = s[y].values
        b_, *_ = np.linalg.lstsq(X, yv, rcond=None); e = yv - X @ b_
        A = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(s["ts"].values).sum().values
        G = len(g); V = A @ (g.T @ g) @ A * G / (G - 1)
        return [b_[1], b_[1] / np.sqrt(V[1, 1]), len(s), G]

    res = {}
    for h in (7, 14, 28):
        s = df[df.h == h].copy(); s["nf"] = -s["f"]
        res[f"h{h}_all_ex_on_minusf"] = ct(s, "nf", "ex")
        fall = s[s.ret28 < 0].copy(); fall["dep"] = -fall["ret28"]; fall["cont"] = -fall["ex"]
        res[f"h{h}_falls_cont_on_depth"] = ct(fall, "dep", "cont")
        res[f"h{h}_falls_cont_on_share"] = ct(fall, "share", "cont")
        rise = s[s.ret28 > 0].copy()
        res[f"h{h}_rises_ex_on_size"] = ct(rise, "ret28", "ex")
        res[f"h{h}_rises_ex_on_share"] = ct(rise, "share", "ex")
    out["slopes"] = pd.DataFrame(res, index=["slope","t","n","dates"]).T.round(4)

    s = df[df.h == 28].dropna(subset=["ret28","share"])
    fall = s[s.ret28 < 0].copy(); fall["cont"] = -fall["ex"]
    fall["qs"] = pd.qcut(fall["share"], 3, labels=False, duplicates="drop")
    fall["qd"] = pd.qcut(-fall["ret28"], 3, labels=False, duplicates="drop")
    out["falls28_cont_depth_x_smooth"] = fall.pivot_table(index="qd", columns="qs", values="cont", aggfunc="mean").round(4)
    out["falls28_n"] = fall.pivot_table(index="qd", columns="qs", values="cont", aggfunc="count")

    a = df[(df.h == 28) & (df.f < 0)].copy(); a["cont"] = -a["ex"]
    def agg(g):
        r = g["cont"].agg(["mean","count","std"]); r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"])); return r.round(4)
    out["act28_by_trend_agit"] = agg(a.groupby(["trend","agit"]))
    out["act28_by_coin"] = agg(a.groupby("coin"))
    out["act28_by_year"] = agg(a.groupby("year"))
    a["fq"] = pd.qcut(-a["f"], 4, labels=False, duplicates="drop")
    out["act28_by_forecast_quartile"] = agg(a.groupby("fq"))
    for h in (7, 14):
        b2 = df[(df.h == h) & (df.f < 0)].copy(); b2["cont"] = -b2["ex"]
        out[f"act{h}_by_trend"] = agg(b2.groupby("trend"))
    return out
