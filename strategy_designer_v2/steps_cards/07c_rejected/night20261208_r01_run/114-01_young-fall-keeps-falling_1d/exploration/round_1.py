def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    agecol = "debug_info.components.fall_age.last_history_value"
    rows = []
    hs = [5, 10, 20, 40]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in hs:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            ret5p = pd.Series(c).pct_change(5).values
            for i in range(0, n, 20):
                if b.loc[i, "regime_trend"] != "falling":
                    continue
                age = b[agecol].iloc[i] if agecol in b else np.nan
                r = {"coin": coin, "win": w, "age": -age if pd.notna(age) else np.nan,
                     "agit": b.loc[i, "regime_agitation"], "year": pd.Timestamp(b.loc[i, "timestamp"]).year,
                     "past5": ret5p[i], "day": pd.Timestamp(b.loc[i, "timestamp"]).floor("D")}
                for h in hs:
                    if i + h < n:
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[(coin, h)]
                        r[f"t{h}"] = c[i + h] / c[i] - 1
                rows.append(r)
    df = pd.DataFrame(rows).dropna(subset=["age"])
    out["n cases"] = len(df)
    out["age describe"] = df["age"].describe()
    df["ageb"] = pd.cut(df["age"], [0, 30, 60, 100, 160, 250, 1000])
    g = df.groupby("ageb", observed=True)
    tab = pd.DataFrame({"n": g.size()})
    for h in hs:
        tab[f"x{h}_mean"] = g[f"x{h}"].mean()
        tab[f"t{h}_mean"] = g[f"t{h}"].mean()
        tab[f"x{h}_t"] = g[f"x{h}"].apply(lambda s: s.mean() / (s.std() / np.sqrt(s.count())) if s.count() > 2 else np.nan)
    out["by age bucket"] = tab
    # correlation of age with excess, per horizon
    cor = {}
    for h in hs:
        d = df.dropna(subset=[f"x{h}"])
        rho, p = stats.spearmanr(d["age"], d[f"x{h}"])
        cor[f"h{h}"] = f"rho {rho:.3f} p {p:.3f} n {len(d)}"
    out["spearman age vs excess"] = pd.Series(cor)
    # by coin: young (<60) vs old
    df["young"] = df["age"] < 60
    out["by coin young/old x20 mean"] = df.pivot_table(index="coin", columns="young", values="x20", aggfunc=["mean", "count"])
    out["by agitation young/old x20"] = df.pivot_table(index="agit", columns="young", values="x20", aggfunc=["mean", "count"])
    out["by year young/old x20"] = df.pivot_table(index="year", columns="young", values="x20", aggfunc=["mean", "count"])
    # rebounds: past 5-day return >0 vs next 10 day, young vs old
    df["bounce"] = df["past5"] > 0
    out["bounce x young: x10 mean"] = df.pivot_table(index="bounce", columns="young", values="x10", aggfunc=["mean", "count"])
    # overall excess in falling regime
    out["overall falling x20 mean,t"] = f"{df['x20'].mean():.4f} t {df['x20'].mean()/(df['x20'].std()/np.sqrt(df['x20'].count())):.2f}"
    return out
