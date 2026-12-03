def explore(data):
    import numpy as np, pandas as pd
    res = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            hh = hi.rolling(20).max(); ll = lo.rolling(20).min()
            b["rpos"] = 2 * (c - ll) / (hh - ll) - 1
            b["ret1"] = r1
            b["vol20"] = r1.rolling(20).std()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["gain"] = b["pos"] * (c.shift(-1) / c - 1)
            b["nxt"] = c.shift(-1) / c - 1
            b["coin"] = coin; b["win"] = w
            for H in (2, 5, 10):
                b[f"f{H}"] = c.shift(-H) / c - 1
                b[f"g{H}"] = (np.arange(len(b)) % H) == 0
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)

    def tcl(df, col):
        d = df[df[col].notna()]
        n = len(d)
        if n < 5: return np.nan
        m = d[col].mean()
        se = np.sqrt((d.groupby("day")[col].apply(lambda x: (x - m).sum()) ** 2).sum()) / n
        return m / se if se > 0 else np.nan

    # horizons, edge vs middle, cc vs ca
    out = []
    for H in (2, 5, 10):
        G = B[B[f"g{H}"] & B[f"f{H}"].notna()].copy()
        G["ex"] = G[f"f{H}"] - G.groupby("coin")[f"f{H}"].transform("mean")
        for reg in ("cc", "ca"):
            R = G[G[reg] & G["rpos"].notna()].copy()
            R["zone"] = pd.cut(R["rpos"], [-1.01, -0.5, 0.5, 1.01], labels=["low", "mid", "high"])
            for z, x in R.groupby("zone"):
                out.append({"H": H, "reg": reg, "zone": z, "n": len(x), "days": x["day"].nunique(),
                            "ex_%": round(100 * x["ex"].mean(), 3), "t": round(tcl(x, "ex"), 2)})
    res["zones_by_H"] = pd.DataFrame(out)

    # book on regime days: long vs short contribution
    C = B[B["cc"] & B["gain"].notna()].copy()
    C["side"] = np.sign(C["pos"])
    res["book_side"] = C.groupby("side").apply(lambda x: pd.Series({"n": len(x), "mean_gain_bps": 1e4 * x["gain"].mean(),
                        "sum_gain_%": 100 * x["gain"].sum(), "mean_nxt_bps": 1e4 * x["nxt"].mean(), "t": tcl(x, "gain")})).round(3)
    # all cc days, next-day return by prior day return quintile (daily, non-overlap h=1)
    C["q1"] = pd.qcut(C["ret1"] / C["vol20"], 5, labels=False, duplicates="drop")
    res["cc_nextday_by_ret1z"] = C.groupby("q1").apply(lambda x: pd.Series({"n": len(x), "nxt_bps": 1e4 * x["nxt"].mean(),
                        "t": tcl(x, "nxt")})).round(3)
    # largest book gain/loss days: what preceded
    C["absg"] = C["gain"].abs()
    top = C.nlargest(20, "absg")
    res["extreme_days"] = pd.Series({"share_gain_pos": (top["gain"] > 0).mean(), "mean_rpos_before": top["rpos"].mean(),
                        "share_long": (top["pos"] > 0).mean(), "sum_top20_gain_%": 100 * top["gain"].sum(),
                        "sum_all_gain_%": 100 * C["gain"].sum()}).round(3)
    return res
