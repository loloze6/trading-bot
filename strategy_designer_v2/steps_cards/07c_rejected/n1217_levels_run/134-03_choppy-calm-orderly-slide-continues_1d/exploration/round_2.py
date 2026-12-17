def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol20 = r.rolling(20).std() * np.sqrt(20)
            for L in (10, 20, 30):
                retL = c / c.shift(L) - 1
                for h in (10, 14, 20):
                    fwd = c.shift(-h) / c - 1
                    idx = np.arange(0, len(b), h)
                    d = pd.DataFrame({
                        "coin": coin, "w": w, "L": L, "h": h, "ts": b["timestamp"].values[idx],
                        "year": pd.to_datetime(b["timestamp"]).dt.year.values[idx],
                        "reg": (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values[idx],
                        "retL": retL.values[idx], "z": (retL / vol20).values[idx], "fwd": fwd.values[idx],
                        "fc": b["forecast"].values[idx]})
                    rows.append(d)
    D = pd.concat(rows).dropna(subset=["fwd", "retL", "z"])
    D["drift"] = D.groupby(["coin", "h", "L"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["exs"] = -D["ex"]  # short-signed excess

    def tclust(g, col="exs"):
        n = len(g); m = g[col].mean()
        dev = (g[col] - m).groupby(g["ts"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / n
        return pd.Series({"n": n, "days": G, "mean_exs": m, "t": m / se if se > 0 else np.nan})

    out = {}
    for regn in ("choppy calm", "choppy agitated"):
        sub = D[(D.reg == regn) & (D.retL < 0)]
        out[f"{regn}: falls, short excess by L,h"] = sub.groupby(["L", "h"]).apply(tclust).round(4)

    # graded: regress short excess on depth (-z) within choppy calm falls
    res = []
    for (L, h), g in D[(D.reg == "choppy calm") & (D.retL < 0)].groupby(["L", "h"]):
        if len(g) > 8:
            sl = stats.linregress(-g["z"], g["exs"])
            sl2 = stats.linregress(-g["retL"], g["exs"])
            res.append({"L": L, "h": h, "n": len(g), "slope_z": sl.slope, "t_z": sl.slope / sl.stderr,
                        "slope_ret": sl2.slope, "t_ret": sl2.slope / sl2.stderr})
    out["choppy calm falls: grade by depth"] = pd.DataFrame(res).round(4)

    # all choppy calm (rise and fall): does -ret predict short excess (graded both ways)
    res = []
    for (L, h), g in D[D.reg == "choppy calm"].groupby(["L", "h"]):
        sl = stats.linregress(-g["z"], g["exs"])
        res.append({"L": L, "h": h, "n": len(g), "slope_z": sl.slope, "t_z": sl.slope / sl.stderr})
    out["choppy calm all: -z vs short excess"] = pd.DataFrame(res).round(4)

    cc = D[(D.reg == "choppy calm") & (D.retL < 0) & (D.L == 20) & (D.h == 10)]
    out["cc falls L20 h10 by year"] = cc.groupby("year").apply(tclust).round(4)
    out["cc falls L20 h10 by coin"] = cc.groupby("coin").apply(tclust).round(4)
    out["cc falls L20 h10 forecast active vs not"] = cc.groupby(cc["fc"] < 0).apply(tclust).round(4)
    ccu = D[(D.reg == "choppy calm") & (D.L == 20) & (D.h == 10)]
    out["cc L20 h10 fall minus up welch"] = pd.Series({
        "fall_mean_exs": ccu[ccu.retL < 0]["exs"].mean(), "up_mean_exs": ccu[ccu.retL >= 0]["exs"].mean(),
        "welch_t": stats.ttest_ind(ccu[ccu.retL < 0]["exs"], ccu[ccu.retL >= 0]["exs"], equal_var=False).statistic})
    return out
