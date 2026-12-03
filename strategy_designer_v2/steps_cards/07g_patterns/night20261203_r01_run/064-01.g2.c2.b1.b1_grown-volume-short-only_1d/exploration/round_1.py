import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            n = len(b)
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            # run length of rising agitated inside window
            run = np.zeros(n); k = 0
            for i in range(n):
                k = k + 1 if ra[i] else 0; run[i] = k
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n), "ra": ra, "run": run,
                "r1": c.pct_change(), "r5": c.pct_change(5), "r20": c.pct_change(20), "r60": c.pct_change(60),
                "dhigh20": c / b["high"].rolling(20).max() - 1,
                "ma50": c / c.rolling(50).mean() - 1,
                "vg": np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean()),
                "v5": np.log(v.rolling(5).mean() / v.rolling(60).mean()),
                "vol20": c.pct_change().rolling(20).std(),
                "rng": (b["high"] - b["low"]) / c,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
            })
            f["volr"] = f["vol20"] / c.pct_change().rolling(90).std()
            for h in (5, 10, 20):
                f[f"fw{h}"] = c.shift(-h) / c - 1
                f[f"g{h}"] = (np.arange(n) % h) == 0
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin over all windows on grid
    for h in (5, 10, 20):
        g = df[df[f"g{h}"]].dropna(subset=[f"fw{h}"])
        drift = g.groupby("coin")[f"fw{h}"].mean()
        df[f"ex{h}"] = df[f"fw{h}"] - df["coin"].map(drift)
    ra = df[df.ra]
    out["share_ra_bars"] = float(df.ra.mean())
    out["ra_bars_per_coin"] = ra.groupby("coin").size()
    feats = ["r1", "r5", "r20", "r60", "dhigh20", "ma50", "vg", "v5", "vol20", "volr", "rng", "clpos", "run"]
    res = []
    for h in (5, 10, 20):
        g = ra[ra[f"g{h}"]]
        for ft in feats:
            s = g.dropna(subset=[ft, f"ex{h}"])
            if len(s) < 30: continue
            q = s[ft].rank(pct=True)
            hi = s.loc[q > 2/3, f"ex{h}"]; lo = s.loc[q <= 1/3, f"ex{h}"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            rho = stats.spearmanr(s[ft], s[f"ex{h}"]).correlation
            res.append({"h": h, "feat": ft, "n": len(s), "hi_mean": hi.mean(), "lo_mean": lo.mean(), "t_hi_lo": t, "rho": rho})
    out["tercile_ra"] = pd.DataFrame(res).round(4)
    # overall forward in RA
    ov = []
    for h in (5, 10, 20):
        s = ra[ra[f"g{h}"]].dropna(subset=[f"fw{h}"])
        ov.append({"h": h, "n": len(s), "fw": s[f"fw{h}"].mean(), "ex": s[f"ex{h}"].mean(),
                   "t_ex": s[f"ex{h}"].mean() / (s[f"ex{h}"].std() / np.sqrt(len(s)))})
    out["ra_overall"] = pd.DataFrame(ov).round(4)
    # weekday daily excess in RA (all bars, h=1 non-overlap trivially)
    d = ra.copy(); d["n1"] = df.loc[ra.index, "fw5"]  # placeholder
    nx = df.groupby(["coin", "win"])["r1"].shift(-1)
    d["nx1"] = nx.loc[ra.index]
    wd = d.groupby("wd")["nx1"].agg(["count", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["weekday_next1_ra"] = wd.round(4)
    # by window in RA, 10d excess
    s = ra[ra["g10"]].dropna(subset=["ex10"])
    out["by_win_ex10"] = s.groupby("win")["ex10"].agg(["count", "mean"]).round(4)
    return out
