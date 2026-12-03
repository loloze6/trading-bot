def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 2, 3, 5]
    for coin, wins in data["bars"].items():
        # drift per h: non-overlapping over all windows
        drift = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            pc = b["close"].shift(1)
            rng = (b["high"] - b["low"])
            mr = rng.shift(1).rolling(30, min_periods=20).mean()
            ret = b["close"] / pc - 1
            rise = (b["close"] - pc).clip(lower=0)
            cl = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            score = rise / mr * cl
            sz = (b["close"] - pc) / mr
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in H:
                fwd = b["close"].shift(-h) / b["close"] - 1
                pos = np.arange(len(b))
                grid = (pos % h == 0)
                d = pd.DataFrame({"coin": coin, "win": w, "year": yr, "h": h, "reg": reg,
                                  "ret": ret, "sz": sz, "cl": cl, "score": score,
                                  "un": fwd - drift[h], "tot": fwd, "grid": grid,
                                  "t": pd.to_datetime(b["timestamp"]).dt.floor("D")})
                rows.append(d[grid & fwd.notna() & sz.notna()])
    D = pd.concat(rows)
    def summ(g):
        x = g["un"]
        # day pooled t
        s = g.groupby("t")["un"].sum()
        n_days = len(s)
        m = x.mean()
        dev = g.assign(dv=g["un"] - m).groupby("t")["dv"].sum()
        se = np.sqrt((dev**2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series({"n": len(x), "days": n_days, "mean_un_%": 100*m, "t": m/se if se else np.nan,
                          "mean_tot_%": 100*g["tot"].mean()})
    out = {}
    R = D[D["reg"]].copy()
    up = R[R["ret"] > 0].copy()
    # quintiles of score per h
    tabs = []
    for h in H:
        u = up[up.h == h].copy()
        u["q"] = pd.qcut(u["score"].rank(method="first"), 5, labels=["q1", "q2", "q3", "q4", "q5"])
        g = u.groupby("q").apply(summ); g["h"] = h
        dn = summ(R[(R.h == h) & (R["ret"] <= 0)]); dn["h"] = h
        g.loc["down"] = dn
        tabs.append(g)
    out["choppycalm: up-day score quintiles vs down days, long-sign unusual"] = pd.concat(tabs)
    # rank corr
    cc = {}
    for h in H:
        u = up[up.h == h]
        r, p = stats.spearmanr(u["score"], u["un"])
        r2, p2 = stats.spearmanr(R[R.h == h]["sz"], R[R.h == h]["un"])
        cc[h] = {"rho_score_up": r, "p": p, "rho_signedsize_all": r2, "p2": p2, "n_up": len(u)}
    out["spearman"] = pd.DataFrame(cc).T
    u2 = up[up.h == 2].copy()
    med = u2["score"].median()
    u2["half"] = np.where(u2["score"] > med, "top", "bot")
    out["h2 per coin x half"] = u2.groupby(["coin", "half"]).apply(summ)
    out["h2 per year x half"] = u2.groupby(["year", "half"]).apply(summ)
    u2["clb"] = pd.cut(u2["cl"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    u2["szb"] = pd.qcut(u2["sz"].rank(method="first"), 3, labels=["small", "med", "big"])
    out["h2 close-loc x rise size"] = u2.groupby(["szb", "clb"]).apply(summ)
    # outside regime comparison
    O = D[(~D["reg"]) & (D.h == 2) & (D["ret"] > 0)].copy()
    O["q"] = pd.qcut(O["score"].rank(method="first"), 5, labels=["q1","q2","q3","q4","q5"])
    out["outside regime h2 up-day quintiles"] = O.groupby("q").apply(summ)
    # down days in regime by size: does a big fall bounce or continue (short side)?
    dn = R[(R.h == 2) & (R["ret"] <= 0)].copy()
    dn["q"] = pd.qcut(dn["sz"].rank(method="first"), 5, labels=["bigfall","q2","q3","q4","smallfall"])
    out["choppycalm h2 down-day size quintiles"] = dn.groupby("q").apply(summ)
    return out
