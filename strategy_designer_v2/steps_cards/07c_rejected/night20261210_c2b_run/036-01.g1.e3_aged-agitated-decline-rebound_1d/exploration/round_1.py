def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            sd20 = pd.Series(r1).rolling(20, min_periods=15).std().shift(1).values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(n); run = 0
            for i in range(n):
                run = run + 1 if fa[i] else 0
                age[i] = run
            raw = np.full(n, np.nan)
            if "debug_info.components" in b.columns:
                for i, v in enumerate(b["debug_info.components"].values):
                    try:
                        d = v if isinstance(v, dict) else (json.loads(v) if isinstance(v, str) else None)
                    except Exception:
                        try: d = ast.literal_eval(v)
                        except Exception: d = None
                    if isinstance(d, dict) and "regime_age" in d:
                        x = d["regime_age"]
                        if isinstance(x, dict) and x.get("last_history_value") is not None:
                            raw[i] = x["last_history_value"]
            for i in range(0, n, 5):
                rec = {"coin": coin, "w": w, "i": i, "fa": fa[i], "age": age[i], "raw": raw[i],
                       "z1": r1[i] / sd20[i] if sd20[i] and not np.isnan(sd20[i]) else np.nan,
                       "agit": b["regime_agitation"].iloc[i], "trend": b["regime_trend"].iloc[i],
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in (1, 3, 5, 10, 20):
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (1, 3, 5, 10, 20):
        df[f"x{h}"] = df[f"f{h}"] - df.groupby("coin")[f"f{h}"].transform("mean")
    out = {}
    fa = df[df.fa]
    out["fa_cases_by_coin"] = fa.groupby("coin").size()
    out["raw_parsed_share"] = float(fa["raw"].notna().mean()) if len(fa) else np.nan
    agev = fa["raw"].where(fa["raw"].notna(), fa["age"])
    fa = fa.assign(agev=agev)
    fa["ageq"] = pd.qcut(fa["agev"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    def summ(g):
        res = {}
        for h in (1, 3, 5, 10, 20):
            x = g[f"x{h}"].dropna()
            res[f"m{h}"] = x.mean(); res[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        res["n"] = len(g)
        return pd.Series(res)
    out["fa_by_age_quartile"] = fa.groupby("ageq").apply(summ)
    out["fa_all"] = summ(fa)
    out["fa_by_coin"] = fa.groupby("coin").apply(summ)
    out["fa_by_year"] = fa.groupby("year").apply(summ)
    out["fa_by_window"] = fa.groupby("w").apply(summ)
    # theme: one-day fall size vs swing
    fa2 = fa.dropna(subset=["z1"]).copy()
    fa2["zq"] = pd.qcut(fa2["z1"].rank(method="first"), 4, labels=["biggest_fall", "q2", "q3", "biggest_rise"])
    out["fa_by_1d_move_quartile"] = fa2.groupby("zq").apply(summ)
    corr = {}
    for h in (1, 3, 5, 10):
        s = fa2.dropna(subset=[f"x{h}"])
        if len(s) > 5:
            lr = stats.linregress(-s["z1"], s[f"x{h}"])
            corr[f"h{h}"] = lr.slope / lr.stderr
        lr2 = stats.linregress(s["agev"], s[f"x{h}"]) if len(s) > 5 else None
        if lr2: corr[f"age_h{h}"] = lr2.slope / lr2.stderr
    out["slope_t_fallsize_and_age"] = pd.Series(corr)
    # all agitated, by trend, for fall size
    ag = df[(df.agit == "agitated")].dropna(subset=["z1"]).copy()
    ag["zq"] = pd.qcut(ag["z1"].rank(method="first"), 4, labels=["biggest_fall", "q2", "q3", "biggest_rise"])
    out["agitated_by_trend_and_1d_quartile_x3"] = ag.groupby(["trend", "zq"])["x3"].agg(["mean", "count"]).unstack()
    out["all_by_regime_x5"] = df.groupby(["trend", "agit"])["x5"].agg(["mean", "count"])
    return out
