def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(b)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - H, H):
                v20 = np.nanstd(r1[max(1, i - 19):i + 1]) if i >= 10 else np.nan
                v60 = np.nanstd(r1[max(1, i - 59):i + 1]) if i >= 40 else np.nan
                ret20 = c[i] / c[i - 20] - 1 if i >= 20 else np.nan
                ret5 = c[i] / c[i - 5] - 1 if i >= 5 else np.nan
                rows.append(dict(coin=coin, w=w, fwd=c[i + H] / c[i] - 1, v20=v20, v60=v60,
                                 ret20=ret20, ret5=ret5, fc=b["forecast"].iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 yr=ts.iloc[i].year, day=ts.iloc[i].normalize()))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["vr"] = df["v20"] / df["v60"]
    df["usual"] = df.groupby("coin")["fwd"].transform("std")
    df["exs"] = df["ex"] / df["usual"]
    out = {}
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series({"n": len(x), "mean_ex": x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    def slope(g, col):
        g = g[[col, "exs"]].dropna()
        if len(g) < 10: return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan})
        r = stats.linregress(g[col], g["exs"])
        return pd.Series({"n": len(g), "slope": r.slope, "t": r.slope / r.stderr})
    ag = df[df.agit == "agitated"].copy()
    ag["vrq"] = pd.qcut(ag["vr"], 5, labels=False, duplicates="drop")
    out["agit_by_volratio_quint"] = ag.groupby("vrq").apply(summ)
    df["vrq"] = pd.qcut(df["vr"], 5, labels=False, duplicates="drop")
    out["all_by_volratio_quint_agit"] = df.groupby(["agit", "vrq"]).apply(summ)
    out["slope_neg_logvr_by_agit"] = df.assign(nlvr=-np.log(df["vr"])).groupby("agit").apply(lambda g: slope(g, "nlvr"))
    out["slope_neg_logvr_by_trend_agitated"] = ag.assign(nlvr=-np.log(ag["vr"])).groupby("trend").apply(lambda g: slope(g, "nlvr"))
    ag["lowv"] = ag["vrq"] <= 1
    out["agit_lowvr_by_year"] = ag[ag.lowv].groupby("yr").apply(summ)
    out["agit_highvr_by_year"] = ag[~ag.lowv].groupby("yr").apply(summ)
    out["agit_lowvr_by_coin"] = ag[ag.lowv].groupby("coin").apply(summ)
    # day-clustered t for agitated low vr minus others
    a = ag.dropna(subset=["vr"]).copy()
    a["dev"] = a["ex"] - a["ex"].mean()
    lo = a[a.lowv].groupby("day")["ex"].sum()
    out["agit_lowvr_dayclust"] = pd.Series({"days": len(lo), "mean_per_case": a[a.lowv]["ex"].mean(),
                                            "t_day": lo.mean() / (lo.std() / np.sqrt(len(lo)))})
    # forecast > 0 cases: gradation by ret20 and by fc
    fp = df[df.fc > 0].copy()
    fp["fq"] = pd.qcut(fp["fc"], 3, labels=False, duplicates="drop")
    out["fcpos_by_fc_tercile"] = fp.groupby("fq").apply(summ)
    fp["vrq3"] = pd.qcut(fp["vr"], 3, labels=False, duplicates="drop")
    out["fcpos_by_vr_tercile"] = fp.groupby("vrq3").apply(summ)
    # ret5 in agitated
    ag["r5q"] = pd.qcut(ag["ret5"], 5, labels=False, duplicates="drop")
    out["agit_by_ret5_quint"] = ag.groupby("r5q").apply(summ)
    return out
