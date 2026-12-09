def explore(data):
    import pandas as pd, numpy as np, json, ast
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean h-return over all windows, grid
        for h in (5, 10, 20):
            pass
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            # age from debug component if possible
            raw = np.full(len(b), np.nan)
            for i, v in enumerate(b["debug_info.components"].values):
                try:
                    d = v if isinstance(v, dict) else ast.literal_eval(v)
                    raw[i] = d["fall_age"]["last_history_value"]
                except Exception:
                    pass
            # run age within window
            run = np.zeros(len(b))
            for i in range(len(b)):
                run[i] = (run[i-1] + 1) if (tr[i] == "falling" and i > 0) else (1 if tr[i] == "falling" else 0)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            r3 = np.full(len(b), np.nan); r3[3:] = c[3:] / c[:-3] - 1
            for h in (5, 10, 20):
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, trend=tr[i], ag=ag[i], run=run[i], raw=raw[i],
                                     fwd=c[i + h] / c[i] - 1, r3=r3[i], yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["mu"]
    out["raw_vs_run_corr"] = float(df.loc[df.trend == "falling", ["raw", "run"]].corr().iloc[0, 1]) if df.raw.notna().any() else "no raw"
    f = df[df.trend == "falling"].copy()
    f["age"] = np.where(f.raw.notna(), np.abs(f.raw), f.run + 20)
    f["agebin"] = pd.cut(f.age, [0, 35, 50, 70, 100, 1000])
    g = f.groupby(["h", "ag", "agebin"])["ex"].agg(["count", "mean", "std"])
    g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    out["falling_by_age_ag_h"] = g.round(4)
    from scipy import stats
    res = []
    for h in (5, 10, 20):
        for a in ("calm", "agitated", "all"):
            s = f[(f.h == h) & ((f.ag == a) | (a == "all"))]
            if len(s) > 10:
                sl = stats.linregress(s.age, s.ex)
                res.append(dict(h=h, ag=a, n=len(s), slope_per10d=sl.slope * 10, t=sl.slope / sl.stderr))
    out["slope_ex_on_age"] = pd.DataFrame(res).round(4)
    # rebounds: after 3-day rise, young vs old
    s = f[(f.h == 10) & (f.r3 > 0)].copy()
    s["young"] = s.age < 50
    out["after_3d_rise_young_vs_old"] = s.groupby(["ag", "young"])["ex"].agg(["count", "mean", "std"]).round(4)
    out["falling_by_coin_h10_young"] = f[f.h == 10].assign(young=f.age < 50).groupby(["coin", "young"])["ex"].agg(["count", "mean"]).round(4)
    out["falling_by_year_h10_young"] = f[f.h == 10].assign(young=f.age < 50).groupby(["yr", "young"])["ex"].agg(["count", "mean"]).round(4)
    return out
