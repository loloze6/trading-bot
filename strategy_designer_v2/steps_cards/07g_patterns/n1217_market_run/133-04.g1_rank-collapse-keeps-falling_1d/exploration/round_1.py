def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 3
    rows = []
    rank_desc = []
    for coin, wins in data["bars"].items():
        # coin drift over all windows, non-overlapping h
        allr = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values
            n = len(b)
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            fwd1 = np.full(n, np.nan)
            fwd1[:n-1] = c[1:] / c[:n-1] - 1
            r1 = pd.Series(c).pct_change().values
            r5 = pd.Series(c).pct_change(5).values
            rk = pd.to_numeric(b["coin_rank"], errors="coerce").values
            rk_prev = pd.Series(rk).shift(1).values
            vol = pd.Series(r1).rolling(30).std().values
            grid = (np.arange(n) % H) == 0
            d = pd.DataFrame({"coin": coin, "w": w, "fwd": fwd, "fwd1": fwd1, "r1": r1, "r5": r5,
                              "rk": rk, "rkp": rk_prev, "vol": vol, "grid": grid,
                              "fc": b["forecast"].values,
                              "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            frames.append(d)
            allr.extend(list(fwd[grid & ~np.isnan(fwd)]))
        drift = np.mean(allr)
        sd = np.std(allr, ddof=1)
        for d in frames:
            d["ex"] = d["fwd"] - drift
            d["z"] = d["ex"] / sd
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    G = D[D["grid"] & D["fwd"].notna()].copy()
    G["chg"] = G["rk"] - G["rkp"]

    def ct(sub, col="ex"):
        s = sub.groupby("day")[col].sum()
        dev = sub.groupby("day")[col].apply(lambda x: (x - sub[col].mean()).sum())
        J = len(dev)
        if J < 3: return np.nan
        se = np.sqrt((dev**2).sum() * J / (J - 1)) / len(sub)
        return sub[col].mean() / se

    def table(key):
        out = []
        for k, sub in G.groupby(key, observed=True):
            out.append({"grp": str(k), "n": len(sub), "mean_ex%": 100*sub["ex"].mean(),
                        "t": ct(sub), "mean_z": sub["z"].mean()})
        return pd.DataFrame(out)

    res = {}
    res["rank describe"] = G["rk"].describe()
    G["rk_q"] = pd.qcut(G["rk"], 5, labels=False, duplicates="drop")
    G["chg_q"] = pd.qcut(G["chg"], 5, labels=False, duplicates="drop")
    G["r1_q"] = pd.qcut(G["r1"], 5, labels=False, duplicates="drop")
    G["r5_q"] = pd.qcut(G["r5"], 5, labels=False, duplicates="drop")
    G["vol_q"] = pd.qcut(G["vol"], 5, labels=False, duplicates="drop")
    G["reg"] = G["trend"].astype(str) + " " + G["agit"].astype(str)
    res["by today rank quintile"] = table("rk_q")
    res["by rank change quintile"] = table("chg_q")
    res["by own 1d return quintile"] = table("r1_q")
    res["by own 5d return quintile"] = table("r5_q")
    res["by vol quintile"] = table("vol_q")
    res["by regime"] = table("reg")
    res["by weekday"] = table("wd")
    # rank quintile within trend
    out = []
    for (tr, q), sub in G.groupby(["trend", "rk_q"]):
        out.append({"trend": tr, "rk_q": q, "n": len(sub), "mean_ex%": 100*sub["ex"].mean(), "t": ct(sub)})
    res["trend x rank quintile"] = pd.DataFrame(out)
    out = []
    for (tr, q), sub in G.groupby(["agit", "rk_q"]):
        out.append({"agit": tr, "rk_q": q, "n": len(sub), "mean_ex%": 100*sub["ex"].mean(), "t": ct(sub)})
    res["agitation x rank quintile"] = pd.DataFrame(out)
    # correlations
    res["spearman fwd vs rk, chg, r1"] = pd.Series({
        "rk": stats.spearmanr(G["rk"], G["ex"], nan_policy="omit")[0],
        "chg": stats.spearmanr(G["chg"], G["ex"], nan_policy="omit")[0],
        "r1": stats.spearmanr(G["r1"], G["ex"], nan_policy="omit")[0],
        "n": len(G)})
    # active short bars
    A = G[G["fc"] < 0]
    res["active cases"] = pd.Series({"n": len(A), "mean_ex%": 100*A["ex"].mean(), "t": ct(A)})
    out = []
    for k, sub in A.groupby("reg"):
        out.append({"reg": k, "n": len(sub), "mean_ex%": 100*sub["ex"].mean(), "t": ct(sub)})
    res["active by regime"] = pd.DataFrame(out)
    return res
