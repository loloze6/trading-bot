def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            raw = b.get("debug_info.components.tested_low.last_history_value")
            raw = raw.values if raw is not None else np.full(len(b), np.nan)
            # step-5-like cases: short forecast rises >= 2 points from lowest short level since last rise
            seen = set(); lvl = 0.0
            for i in range(len(f)):
                s = -f[i] if f[i] < 0 else 0.0
                if s <= 0:
                    lvl = 0.0; continue
                if s - lvl >= 2:
                    cell = i // 5
                    lvl = s
                    if cell in seen:
                        continue
                    seen.add(cell)
                    r = {"coin": coin, "window": w, "trend": b["regime_trend"].iloc[i],
                         "agit": b["regime_agitation"].iloc[i], "raw": raw[i], "s": s,
                         "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                         "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                    for h in H:
                        if i + h < len(c):
                            tot = -(c[i + h] / c[i] - 1)
                            r[f"tot{h}"] = tot; r[f"unu{h}"] = tot + drift[(coin, h)]
                        else:
                            r[f"tot{h}"] = np.nan; r[f"unu{h}"] = np.nan
                    rows.append(r)
                else:
                    lvl = min(lvl, s) if lvl > 0 else s
    d = pd.DataFrame(rows)

    def summ(g, col="unu5"):
        g = g.dropna(subset=[col]); x = g[col]
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean%": np.nan, "t": np.nan})
        dd = g.groupby("day")[col].sum() - x.mean() * g.groupby("day").size()
        se = np.sqrt((dd ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "days": g["day"].nunique(), "mean%": 100 * x.mean(), "t": x.mean() / se if se > 0 else np.nan})

    out = {"ncases": len(d), "all_h5": summ(d).to_frame().T}
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    fa = d[d["trend"] == "falling"].copy()
    out["falling_by_h"] = pd.DataFrame({h: summ(fa, f"unu{h}") for h in H}).T
    out["falling_total_by_h"] = pd.DataFrame({h: summ(fa, f"tot{h}") for h in H}).T
    out["falling_by_year"] = fa.groupby("year").apply(summ)
    out["falling_by_coin"] = fa.groupby("coin").apply(summ)
    fa["rh"] = (fa["raw"] > fa["raw"].median()).astype(int)
    out["falling_raw_half"] = fa.groupby("rh").apply(summ)
    fa["sh"] = (fa["s"] > fa["s"].median()).astype(int)
    out["falling_forecast_half"] = fa.groupby("sh").apply(summ)
    nf = d[d["trend"] != "falling"].copy()
    nf["rh"] = (nf["raw"] > nf["raw"].median()).astype(int)
    out["notfalling_raw_half"] = nf.groupby("rh").apply(summ)
    out["falling_window_sign"] = pd.Series({"windows": fa["window"].nunique(),
        "windows_mean_pos": int((fa.groupby("window")["unu5"].mean() > 0).sum())})
    return out
