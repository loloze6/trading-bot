def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    case_rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20).std(ddof=1)
            r3 = c / c.shift(3) - 1
            fall = (r3 / (sd * np.sqrt(3))).shift(3)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            sharp = fall <= -2
            fc = b["forecast"].astype(float)
            yr = pd.to_datetime(b["timestamp"]).dt.year.iloc[0]
            rows.append({"coin": coin, "w": w, "year": yr, "bars": len(b),
                         "ra_bars": int(ra.sum()), "sharp_all": int(sharp.sum()),
                         "sharp_in_ra": int((sharp & ra).sum()),
                         "fc_neg": int((fc < 0).sum()), "fc_le_-2": int((fc <= -2).sum()),
                         "trend_unknown": int((b["regime_trend"] == "unknown").sum()),
                         "agit_unknown": int((b["regime_agitation"] == "unknown").sum())})
            # grid cases
            fwd = c.shift(-5) / c - 1
            for i in range(0, len(b), 5):
                if fc.iloc[i] <= -2 and not np.isnan(fwd.iloc[i]):
                    case_rows.append({"coin": coin, "w": w, "fc": fc.iloc[i], "ret5": fwd.iloc[i]})
    df = pd.DataFrame(rows)
    cases = pd.DataFrame(case_rows)
    out = {}
    out["per_coin"] = df.groupby("coin")[["bars", "ra_bars", "sharp_all", "sharp_in_ra", "fc_neg", "fc_le_-2", "trend_unknown", "agit_unknown"]].sum()
    out["per_year"] = df.groupby("year")[["bars", "ra_bars", "sharp_all", "sharp_in_ra", "fc_le_-2"]].sum()
    out["totals"] = df[["bars", "ra_bars", "sharp_all", "sharp_in_ra", "fc_neg", "fc_le_-2"]].sum()
    out["share_ra"] = float(df.ra_bars.sum() / df.bars.sum())
    out["sharp_rate_all"] = float(df.sharp_all.sum() / df.bars.sum())
    out["sharp_rate_in_ra"] = float(df.sharp_in_ra.sum() / max(df.ra_bars.sum(), 1))
    if len(cases):
        out["cases_by_coin"] = cases.groupby("coin")["ret5"].agg(["count", "mean", "std"])
        out["cases_all"] = cases["ret5"].agg(["count", "mean", "std", "median"])
    out["window_len_stats"] = df["bars"].describe()
    return out
