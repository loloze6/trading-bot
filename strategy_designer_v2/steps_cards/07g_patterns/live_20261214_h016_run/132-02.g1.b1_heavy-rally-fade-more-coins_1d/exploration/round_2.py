def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            v = b["volume"].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            df["ts"] = pd.to_datetime(b["timestamp"])
            df["day"] = df["ts"].dt.floor("D")
            df["yr"] = df["ts"].dt.year
            df["z"] = r / sd.shift(1)
            for k in (3, 5, 10):
                df[f"z{k}"] = (c / c.shift(k) - 1) / (sd.shift(k) * np.sqrt(k))
            df["vr5"] = v.rolling(5).mean() / v.shift(5).rolling(20).mean()
            hi20 = b["high"].astype(float).rolling(20).max()
            lo20 = b["low"].astype(float).rolling(20).min()
            df["rpos"] = (c - lo20) / (hi20 - lo20).replace(0, np.nan)
            for h in (1, 2, 3):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            df["alloc"] = b["postRebalance_current_allocation"].astype(float)
            df["bk"] = b["postRebalance_total_value"].astype(float)
            df["bkr"] = df["bk"].shift(-1) / df["bk"] - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = {h: d[d["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (1, 2, 3)}
    def meas(mask, h):
        x = d[mask & d[f"f{h}"].notna()].copy()
        if len(x) < 2:
            return [len(x), 0, np.nan, np.nan]
        x["cell"] = x["pos"] // h
        x = x.drop_duplicates(["coin", "win", "cell"])
        x["ex"] = -(x[f"f{h}"] - x["coin"].map(drift[h]))
        s = x.groupby("day")["ex"].sum()
        nd = len(s); m = x["ex"].mean()
        se = s.std(ddof=1) * np.sqrt(nd) / len(x) if nd > 1 else np.nan
        return [len(x), nd, m, m / se if se else np.nan]
    ca = d["ca"]
    out = {}
    res = []
    for k in (3, 5, 10):
        for lo, hi in [(-99, 0), (0, 1), (1, 1.5), (1.5, 2.5), (2.5, 99)]:
            mk = ca & (d[f"z{k}"] > lo) & (d[f"z{k}"] <= hi)
            for h in (1, 3):
                res.append([k, f"{lo}-{hi}", h] + meas(mk, h))
    out["stretch_grades"] = pd.DataFrame(res, columns=["k", "bin", "h", "n", "days", "mean", "t"])
    # spearman of z5 vs next-day short excess, CA, grid h=1 (all bars)
    x = d[ca & d["f1"].notna() & d["z5"].notna()].copy()
    x["ex"] = -(x["f1"] - x["coin"].map(drift[1]))
    rho, p = stats.spearmanr(x["z5"], x["ex"])
    out["spearman_z5_ex1"] = pd.Series([rho, p, len(x)], index=["rho", "p", "n"])
    s5 = ca & (d["z5"] > 1.5)
    out["z5hi_by_coin"] = pd.DataFrame([[cn] + meas(s5 & (d["coin"] == cn), 1) for cn in d["coin"].unique()],
                                       columns=["coin", "n", "days", "mean", "t"])
    out["z5hi_by_year"] = pd.DataFrame([[y] + meas(s5 & (d["yr"] == y), 1) for y in sorted(d["yr"].unique())],
                                       columns=["yr", "n", "days", "mean", "t"])
    med = d.loc[s5, "vr5"].median()
    out["z5hi_by_vol5"] = pd.DataFrame([["heavy"] + meas(s5 & (d["vr5"] > med), 1),
                                        ["light"] + meas(s5 & (d["vr5"] <= med), 1)],
                                       columns=["vol", "n", "days", "mean", "t"])
    res = []
    for lo, hi in [(0, 0.5), (0.5, 0.8), (0.8, 0.95), (0.95, 1.01)]:
        mk = ca & (d["rpos"] >= lo) & (d["rpos"] < hi)
        for h in (1, 3):
            res.append([f"{lo}-{hi}", h] + meas(mk, h))
    out["range_position"] = pd.DataFrame(res, columns=["rpos", "h", "n", "days", "mean", "t"])
    # book: active bars, gain distribution
    a = d[(d["alloc"] < 0) & d["bkr"].notna()]
    out["book_active"] = pd.Series([len(a), a["bkr"].mean(), (a["bkr"] > 0).mean(),
                                    a["bkr"].nlargest(5).sum(), a["bkr"].nsmallest(5).sum(), a["bkr"].sum()],
                                   index=["n", "mean", "share_pos", "top5", "bottom5", "sum"])
    a2 = a.copy(); a2["zb"] = pd.cut(a2["z5"], [-99, 1, 1.5, 2.5, 99])
    out["book_by_z5"] = a2.groupby("zb", observed=True)["bkr"].agg(["count", "mean"])
    return out
