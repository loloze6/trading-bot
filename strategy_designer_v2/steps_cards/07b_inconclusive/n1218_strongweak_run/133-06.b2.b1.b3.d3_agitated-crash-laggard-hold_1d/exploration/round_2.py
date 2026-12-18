def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in [3, 5]:
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rr), np.std(rr, ddof=1))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            lr = np.log(c / c.shift(1))
            O = pd.concat([np.log(pd.to_numeric(df[f"other_close_{k}"], errors="coerce") /
                                  pd.to_numeric(df[f"other_close_{k}"], errors="coerce").shift(1))
                           for k in range(1, 12) if f"other_close_{k}" in df], axis=1)
            allm = pd.concat([lr, O], axis=1).mean(axis=1)
            othm = O.mean(axis=1)
            f = df["forecast"].fillna(0).values
            low = 0.0; used_cells = set()
            for i in range(len(df)):
                # step-5-like case: forecast rise >= 2 from lowest long level since last bet
                is_case = False
                if f[i] - low >= 2:
                    cell = i // 3
                    if cell not in used_cells:
                        is_case = True; used_cells.add(cell)
                    low = f[i]
                else:
                    low = min(low, f[i])
                crash = (allm.iloc[i] <= -0.05 and lr.iloc[i] < allm.iloc[i]
                         and df["regime_agitation"].iloc[i] == "agitated")
                if not (is_case or crash):
                    continue
                r = {"coin": coin, "win": w, "day": str(df["timestamp"].iloc[i])[:10],
                     "case": is_case, "crash": crash, "fc": f[i], "mkt": allm.iloc[i],
                     "lag": lr.iloc[i] - othm.iloc[i], "ag": df["regime_agitation"].iloc[i],
                     "first": i == 0 or f[i - 1] == 0}
                for h in [3, 5]:
                    if i + h < len(df):
                        m, s = drift[(coin, h)]
                        r[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - m
                rows.append(r)
    d = pd.DataFrame(rows)

    def ct(sub, col="x3"):
        sub = sub.dropna(subset=[col])
        if len(sub) < 3:
            return pd.Series({"n": len(sub), "days": np.nan, "mean": np.nan, "t": np.nan})
        mu = sub[col].mean()
        g = sub.groupby("day")[col].apply(lambda v: (v - mu).sum())
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(sub)
        return pd.Series({"n": len(sub), "days": D, "mean": mu, "t": mu / se if se > 0 else np.nan})

    out = {}
    out["cases_x3"] = ct(d[d.case])
    out["cases_x5"] = ct(d[d.case], "x5")
    out["case_and_crash_x3"] = ct(d[d.case & d.crash])
    out["case_not_crash_x3"] = ct(d[d.case & ~d.crash])
    out["crash_not_case_x3"] = ct(d[~d.case & d.crash])
    out["case_not_crash_firstbar_share"] = d[d.case & ~d.crash]["first"].mean() if (d.case & ~d.crash).any() else np.nan
    out["case_not_crash_mkt_mean"] = d[d.case & ~d.crash]["mkt"].mean()
    cr = d[d.crash].copy()
    cr["mq"] = pd.cut(cr["mkt"], [-1, -0.10, -0.075, -0.05], labels=["<-10%", "-10..-7.5%", "-7.5..-5%"])
    out["crash_by_mkt_level_x3"] = cr.groupby("mq").apply(ct)
    cr["first_crash"] = cr["first"]
    out["crash_first_vs_repeat_x3"] = cr.groupby("first_crash").apply(ct)
    out["crash_by_window_x3"] = cr.groupby("win").apply(ct)
    return out
