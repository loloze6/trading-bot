def explore(data):
    import numpy as np, pandas as pd
    out = {}
    H = [1, 3]
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values; op = b["open"].values
            r1 = pd.Series(c).pct_change().values
            r20 = pd.Series(c).pct_change(20).values
            rng = (hi - lo)
            loc = np.where(rng > 0, (c - lo) / np.where(rng > 0, rng, 1), np.nan)
            uwick = np.where(rng > 0, (hi - np.maximum(c, op)) / np.where(rng > 0, rng, 1), np.nan)
            wid = rng / c
            wmed = pd.Series(wid).rolling(30, min_periods=10).median().values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            year = pd.to_datetime(b["timestamp"]).dt.year.values
            for h in H:
                for i in range(0, len(c) - h, h):
                    if not fa[i] or np.isnan(r1[i]):
                        continue
                    f = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, year=year[i], h=h, r1=r1[i], r20=r20[i], loc=loc[i],
                                     uwick=uwick[i], wrel=wid[i] / wmed[i] if wmed[i] > 0 else np.nan,
                                     short_unus=-(f - drift[h]), short_fwd=-f))
    df = pd.DataFrame(rows)

    def summ(g):
        n = len(g); m = g["short_unus"].mean()
        t = m / (g["short_unus"].std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series(dict(n=n, short_unus_pct=100 * m, t=t, short_fwd_pct=100 * g["short_fwd"].mean()))
    up = df[df.r1 > 0].copy()
    up["locbin"] = pd.cut(up["loc"], [-0.01, 0.5, 0.8, 1.01], labels=["close low half", "mid", "near high"])
    out["up_by_close_loc"] = up.groupby(["h", "locbin"], observed=True).apply(summ)
    up["uwbin"] = pd.cut(up["uwick"], [-0.01, 0.15, 0.4, 1.01], labels=["small wick", "mid", "long upper wick"])
    out["up_by_upper_wick"] = up.groupby(["h", "uwbin"], observed=True).apply(summ)
    up["r20bin"] = pd.qcut(up["r20"], 3, labels=["deep fall", "mid", "bounce"])
    out["up_by_r20"] = up.groupby(["h", "r20bin"], observed=True).apply(summ)
    allr = df.copy()
    allr["r20bin"] = pd.qcut(allr["r20"], 4, labels=["deep fall", "fall", "mild", "bounce"])
    out["all_by_r20_short"] = allr.groupby(["h", "r20bin"], observed=True).apply(summ)
    allr["wbin"] = pd.qcut(allr["wrel"], 3, labels=["narrow", "normal", "wide"])
    out["all_by_width_dir"] = allr.groupby(["h", "wbin", allr.r1 > 0], observed=True).apply(summ)
    out["all_by_year_h3"] = df[df.h == 3].groupby("year").apply(summ)
    out["all_by_coin_h3"] = df[df.h == 3].groupby("coin").apply(summ)
    return out
