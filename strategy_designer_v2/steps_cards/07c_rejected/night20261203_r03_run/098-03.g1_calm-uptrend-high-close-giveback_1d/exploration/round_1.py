def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in (1, 2, 3, 5):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            rng = (hi - lo)
            clv = ((c - lo) / rng).where(rng > 0, 0.5)
            r1 = c.pct_change()
            sw = r1.rolling(20, min_periods=10).std()
            scaled = r1 / sw
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in (1, 2, 3, 5):
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    if not rc.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=b["timestamp"].iloc[i],
                                     clv=clv.iloc[i], sc=scaled.iloc[i],
                                     ex=fr - drift[(coin, h)], tot=fr,
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows).dropna(subset=["clv", "sc"])
    out = {}
    def summ(g):
        n = len(g); m = g["ex"].mean(); s = g["ex"].std()
        return pd.Series({"n": n, "mean_ex_pct": 100 * m, "t": m / (s / np.sqrt(n)) if n > 2 else np.nan,
                          "mean_tot_pct": 100 * g["tot"].mean()})
    # quintiles of clv by horizon
    d["q_clv"] = d.groupby("h")["clv"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    d["q_sc"] = d.groupby("h")["sc"].transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    out["by_h_clv_quintile"] = d.groupby(["h", "q_clv"]).apply(summ)
    out["by_h_scaledrise_quintile"] = d.groupby(["h", "q_sc"]).apply(summ)
    d2 = d[d.h == 2]
    out["h2_clv_x_sc_quintile_mean_ex_pct"] = d2.pivot_table(index="q_clv", columns="q_sc", values="ex", aggfunc="mean") * 100
    out["h2_clv_x_sc_counts"] = d2.pivot_table(index="q_clv", columns="q_sc", values="ex", aggfunc="count")
    # combined stretch: clv * positive scaled rise
    d["stretch"] = d["clv"] * d["sc"].clip(lower=0)
    corr = []
    for h, g in d.groupby("h"):
        for col in ("clv", "sc", "stretch"):
            r, p = stats.spearmanr(g[col], g["ex"])
            corr.append(dict(h=h, var=col, rho=r, n=len(g), t=r * np.sqrt((len(g) - 2) / (1 - r * r))))
    out["rank_corr_by_h"] = pd.DataFrame(corr)
    # top clv quintile by coin, by year, h=2
    top = d2[d2.q_clv == 4]
    out["h2_topclv_by_coin"] = top.groupby("coin").apply(summ)
    out["h2_topclv_by_year"] = top.groupby("yr").apply(summ)
    out["h2_all_by_coin"] = d2.groupby("coin").apply(summ)
    # rises vs falls days
    d2 = d2.assign(up=d2["sc"] > 0)
    out["h2_up_vs_down_day_by_clvhalf"] = d2.groupby(["up", d2["clv"] > 0.5]).apply(summ)
    return out
