import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    H = [5, 10]
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(allr) if allr else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            sma20 = c.rolling(20).mean()
            f = pd.DataFrame({
                "dist20": (c / sma20 - 1) / sd20,
                "ret5": (c / c.shift(5) - 1) / (sd20 * np.sqrt(5)),
                "ret20": (c / c.shift(20) - 1) / (sd20 * np.sqrt(20)),
                "ret1": r / sd20,
                "rangepos20": (c - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min()),
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "volratio": b["volume"] / b["volume"].rolling(20).mean(),
                "sd20": sd20,
                "sdratio": sd20 / r.rolling(60).std(),
                "dayrange": ((b["high"] - b["low"]) / c) / sd20,
            })
            ts = pd.to_datetime(b["timestamp"])
            f["weekday"] = ts.dt.weekday
            f["year"] = ts.dt.year
            f["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            f["coin"] = coin; f["win"] = w
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"ex{h}"] = fr - coin_mean[(coin, h)]
                f[f"g{h}"] = False
                idx = list(range(0, len(c) - h, h))
                f.loc[idx, f"g{h}"] = True
            f["day"] = ts.dt.floor("D")
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    feats = ["dist20", "ret5", "ret20", "ret1", "rangepos20", "clv", "volratio", "sd20", "sdratio", "dayrange"]
    for h in H:
        g = df[df[f"g{h}"] & df["inreg"]].dropna(subset=[f"ex{h}"])
        out[f"n_cases_h{h}"] = len(g)
        out[f"mean_ex_h{h}"] = f"{g[f'ex{h}'].mean():.4f} t={stats.ttest_1samp(g[f'ex{h}'], 0).statistic:.2f}"
        tab = []
        for ft in feats:
            gg = g.dropna(subset=[ft])
            if len(gg) < 30: continue
            rho, p = stats.spearmanr(gg[ft], gg[f"ex{h}"])
            q = pd.qcut(gg[ft], 4, labels=False, duplicates="drop")
            m = gg.groupby(q)[f"ex{h}"].mean()
            top, bot = gg[q == q.max()][f"ex{h}"], gg[q == 0][f"ex{h}"]
            tw = stats.ttest_ind(top, bot, equal_var=False).statistic
            tab.append({"feat": ft, "n": len(gg), "rho": round(rho, 3), "p": round(p, 3),
                        "q1": round(m.iloc[0], 4), "q2": round(m.iloc[1], 4), "q3": round(m.iloc[2], 4),
                        "q4": round(m.iloc[-1], 4), "t_q4_q1": round(tw, 2)})
        out[f"features_h{h}"] = pd.DataFrame(tab)
        out[f"weekday_h{h}"] = g.groupby("weekday")[f"ex{h}"].agg(["count", "mean"]).round(4)
        out[f"coin_h{h}"] = g.groupby("coin")[f"ex{h}"].agg(["count", "mean"]).round(4)
        out[f"year_h{h}"] = g.groupby("year")[f"ex{h}"].agg(["count", "mean"]).round(4)
    # all-bars (overlapping) daily next-day return in regime by features, informational
    d = df[df["inreg"]].copy()
    out["share_inreg_bars"] = round(df["inreg"].mean(), 3)
    return out
