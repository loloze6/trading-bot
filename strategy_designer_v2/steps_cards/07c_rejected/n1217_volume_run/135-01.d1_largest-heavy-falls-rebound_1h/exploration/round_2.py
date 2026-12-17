def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [12, 24, 48]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            z = r24 / r24.abs().rolling(720, min_periods=200).mean()
            vr = v.rolling(24).mean() / v.shift(24).rolling(720, min_periods=200).mean()
            n = len(b)
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                ts = pd.to_datetime(b["timestamp"].values[idx])
                d = pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z.values[idx], "vr": vr.values[idx],
                                  "fwd": fwd.values[idx], "fc": b["forecast"].values[idx].astype(float),
                                  "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                                  "day": ts.floor("D"), "wnum": int(w[1:])})
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["un"] = df["fwd"] - df["drift"]
    df = df.dropna(subset=["z", "vr"])
    df["prod"] = -df["z"] * df["vr"]

    def tday(g):
        s = g.groupby("day")["un"].sum()
        nd = len(s)
        if nd < 5: return np.nan
        return (g["un"].sum() / nd) / (s.std(ddof=1) / np.sqrt(nd))

    def summ(g):
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_un%": 100 * g["un"].mean(),
                          "t_day": tday(g), "mean_tot%": 100 * g["fwd"].mean(),
                          "mean_prod": g["prod"].mean(), "mean_fc": g["fc"].mean()})
    out = {}
    falls = df[df["prod"] > 0].copy()
    falls["dec"] = falls.groupby("h")["prod"].transform(lambda x: pd.qcut(x, 10, labels=False, duplicates="drop"))
    out["falls by prod decile x h"] = falls.groupby(["h", "dec"]).apply(summ)
    sp = []
    for h in H:
        g = falls[falls.h == h]
        r, p = stats.spearmanr(g["prod"], g["un"])
        g2 = g[g.dec >= 5]
        r2, p2 = stats.spearmanr(g2["prod"], g2["un"])
        sp.append({"h": h, "rho_all_falls": r, "p": p, "rho_top_half": r2, "p_top": p2})
    out["spearman prod vs un"] = pd.DataFrame(sp).set_index("h")
    # forecast buckets (what the book traded)
    df["fcb"] = pd.cut(df["fc"], [-0.01, 0.001, 2, 8, 20.01], labels=["0", "0-2", "2-8", "8-20"])
    out["by forecast bucket x h"] = df.groupby(["h", "fcb"]).apply(summ)
    # overlap of forecast>=2 with top quintile prod
    f = falls.copy()
    f["topq"] = f["dec"] >= 8
    f["fc2"] = f["fc"] >= 2
    out["fc>=2 vs top quintile prod, h24"] = f[f.h == 24].groupby(["topq", "fc2"]).apply(summ)
    # top quintile at 24h: windows half split, side by agitation
    t24 = falls[(falls.h == 24) & (falls.dec >= 8)].copy()
    t24["half"] = np.where(t24["wnum"] <= 12, "w<=12", "w13-18")
    out["top quintile h24 by window half"] = t24.groupby("half").apply(summ)
    out["top quintile h24 by agitation"] = t24.groupby("agit").apply(summ)
    out["top quintile h24 by trend"] = t24.groupby("trend").apply(summ)
    # size alone vs volume alone at 24h
    f24 = falls[falls.h == 24].copy()
    f24["zq"] = pd.qcut(-f24["z"], 3, labels=["small", "mid", "large"])
    f24["vq"] = pd.qcut(f24["vr"], 3, labels=["light", "mid", "heavy"])
    out["falls24 by size x vol"] = f24.groupby(["zq", "vq"]).apply(summ)[["n", "mean_un%", "t_day", "mean_tot%"]]
    return out
