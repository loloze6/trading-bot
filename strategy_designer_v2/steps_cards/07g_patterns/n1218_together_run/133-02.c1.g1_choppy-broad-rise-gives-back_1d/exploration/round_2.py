def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr) if allr else 0.0
        # usual move
        usual = np.std(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]]
            o3 = oc / oc.shift(3) - 1
            nvalid = o3.notna().sum(axis=1)
            share_up = (o3 > 0).sum(axis=1) / nvalid.replace(0, np.nan)
            r3 = c / c.shift(3) - 1
            fwd = c.shift(-H) / c - 1
            for i in np.arange(0, len(b), H):
                if i < 3 or pd.isna(fwd.iloc[i]) or nvalid.iloc[i] < 3:
                    continue
                rows.append(dict(coin=coin, w=w, day=str(b["timestamp"].iloc[i])[:10],
                                 year=str(b["timestamp"].iloc[i])[:4],
                                 r3=r3.iloc[i], share=share_up.iloc[i],
                                 ex=fwd.iloc[i] - drift, z=(fwd.iloc[i] - drift) / usual,
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)

    def summ(g):
        d = g.groupby("day")["ex"].sum()
        t = d.mean() / (d.std() / np.sqrt(len(d))) if len(d) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(d), mean_ex=g["ex"].mean(), t_day=t))

    out = {}
    cu = df[df["r3"] > 0].copy()
    cu["sb"] = pd.cut(cu["share"], [-0.01, 0.5, 0.75, 1.01], labels=["half_or_less", "mid", "high"])
    out["coinup_by_agit_share"] = cu.groupby(["agit", "sb"]).apply(summ)
    cal = cu[cu["agit"] == "calm"]
    out["calm_coinup_share_spearman"] = float(stats.spearmanr(cal["share"], cal["ex"])[0])
    out["calm_coinup_n"] = len(cal)
    calm_broad = cal[cal["share"] > 0.5]
    out["calm_broad_by_year"] = calm_broad.groupby("year").apply(summ)
    out["calm_broad_by_coin"] = calm_broad.groupby("coin").apply(summ)
    ag = cu[cu["agit"] == "agitated"]
    ag_broad = ag[ag["share"] > 0.5]
    out["agit_broad_by_year"] = ag_broad.groupby("year").apply(summ)
    out["agit_coinup_share_spearman"] = float(stats.spearmanr(ag["share"], ag["ex"])[0])
    # mirror: coin down with most down, by agitation
    cd = df[df["r3"] < 0].copy()
    cd["sb"] = pd.cut(cd["share"], [-0.01, 0.25, 0.5, 1.01], labels=["most_down", "mid", "few_down"])
    out["coindown_by_agit_share"] = cd.groupby(["agit", "sb"]).apply(summ)
    return out
