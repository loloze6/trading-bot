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
            dep_c = b.get("debug_info.components.fall_depth.post_pipeline_value")
            sm_c = b.get("debug_info.components.fall_smoothness.post_pipeline_value")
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
                                 b["regime_agitation"].iloc[i], pd.Timestamp(b["timestamp"].iloc[i]).year,
                                 dep_c.iloc[i] if dep_c is not None else np.nan,
                                 sm_c.iloc[i] if sm_c is not None else np.nan))
    df = pd.DataFrame(rows, columns=["coin","w","h","fwd","f","ret28","share","ts","trend","agit","year","pdep","psm"])
    df["ex"] = df["fwd"] - df.groupby(["coin","h"])["fwd"].transform("mean")
    df["cont"] = -df["ex"]
    df["nf"] = -df["f"]; df["npdep"] = -df["pdep"]; df["npsm"] = -df["psm"]
    out = {}

    def ct(s, xs, y):
        s = s.dropna(subset=xs + [y])
        if len(s) < 20: return {"n": len(s)}
        X = np.column_stack([np.ones(len(s))] + [s[x].values for x in xs]); yv = s[y].values
        b_, *_ = np.linalg.lstsq(X, yv, rcond=None); e = yv - X @ b_
        A = np.linalg.pinv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(s["ts"].values).sum().values
        G = len(g); V = A @ (g.T @ g) @ A * G / (G - 1)
        o = {"n": len(s), "dates": G}
        for k, x in enumerate(xs):
            o[f"b_{x}"] = b_[k+1]; o[f"t_{x}"] = b_[k+1] / np.sqrt(V[k+1, k+1])
        return o

    res = {}
    for h in (7, 14, 28):
        s = df[df.h == h]
        for tr, grp in [("falling", s[s.trend == "falling"]), ("notfalling", s[s.trend.isin(["rising","choppy"])]), ("all", s)]:
            res[f"h{h}_{tr}_cont_on_nf"] = ct(grp, ["nf"], "cont")
            res[f"h{h}_{tr}_cont_on_dep_sm"] = ct(grp, ["npdep", "npsm"], "cont")
    out["slopes"] = pd.DataFrame(res).T.round(4)

    a = df[(df.f < 0) & df.trend.isin(["rising","choppy"])]
    def agg(g):
        r = g["cont"].agg(["mean","count","std"]); r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"])); return r.round(4)
    out["h7_notfalling_by_year"] = agg(a[a.h == 7].groupby("year"))
    out["h7_notfalling_by_coin"] = agg(a[a.h == 7].groupby("coin"))
    b7 = a[a.h == 7].copy(); b7["fq"] = pd.qcut(b7["nf"], 3, labels=False, duplicates="drop")
    out["h7_notfalling_by_fq"] = agg(b7.groupby("fq"))
    b7["sq"] = pd.qcut(b7["share"], 3, labels=False, duplicates="drop")
    out["h7_notfalling_by_shareq"] = agg(b7.groupby("sq"))
    f7 = df[(df.h == 7) & (df.f < 0) & (df.trend == "falling")]
    out["h7_falling_by_agit"] = agg(f7.groupby("agit"))
    # raw totals, active cases, not-falling vs falling, h7 and h28
    tot = df[df.f < 0].copy(); tot["grp"] = np.where(tot.trend.isin(["rising","choppy"]), "notfalling", tot.trend)
    out["fwd_raw_by_grp_h"] = tot.groupby(["h","grp"])["fwd"].agg(["mean","count"]).round(4)
    return out
