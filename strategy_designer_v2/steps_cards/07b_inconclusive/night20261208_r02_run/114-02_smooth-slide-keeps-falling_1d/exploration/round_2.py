def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        drifts = {}
        for H in (7, 14, 28):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drifts[H] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            c = b["close"].values
            tr = b["regime_trend"].values
            for H in (7, 14, 28):
                for i in range(28, len(c) - H, H):
                    seg = c[i - 28:i + 1]
                    den = np.sum(np.abs(np.diff(seg)))
                    if den <= 0:
                        continue
                    r28 = c[i] / c[i - 28] - 1
                    er = abs(seg[-1] - seg[0]) / den
                    r = c[i + H] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, H=H, r28=r28, er=er, sig=r28 * er,
                                     ex=r - drifts[H], tr=tr[i], day=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)

    def summ(g, col):
        dd = g.groupby("day")[col].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(g), "mean": g[col].mean(), "t_day": t})

    # falls: short-side excess by ER quartile and horizon
    f = d[d["r28"] < 0].copy()
    f["exs"] = -f["ex"]
    f["erq"] = f.groupby("H")["er"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["fall_short_ex_by_H_ERq"] = f.groupby(["H", "erq"]).apply(lambda g: summ(g, "exs"))
    # slope of exs on er within falls, by horizon (rank corr)
    out["fall_spearman_er_vs_exs_by_H"] = f.groupby("H").apply(lambda g: g["er"].corr(g["exs"], method="spearman"))
    out["fall_spearman_sig_vs_exs_by_H"] = f.groupby("H").apply(lambda g: (-g["sig"]).corr(g["exs"], method="spearman"))
    # rises: long-side excess by ER quartile and horizon
    r = d[d["r28"] > 0].copy()
    r["erq"] = r.groupby("H")["er"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["rise_long_ex_by_H_ERq"] = r.groupby(["H", "erq"]).apply(lambda g: summ(g, "ex"))
    # signed both-sides continuation: direction*ex, by ER quartile, 14d
    d14 = d[d["H"] == 14].copy()
    d14["cont"] = np.sign(d14["r28"]) * d14["ex"]
    d14["erq"] = pd.qcut(d14["er"], 4, labels=False, duplicates="drop")
    out["both_cont_14_by_ERq"] = d14.groupby("erq").apply(lambda g: summ(g, "cont"))
    # falls 14d by trend and ER half
    f14 = f[f["H"] == 14].copy()
    f14["smooth"] = f14["er"] > f14["er"].median()
    out["fall14_by_trend_smoothhalf"] = f14.groupby(["tr", "smooth"]).apply(lambda g: summ(g, "exs"))
    return out
