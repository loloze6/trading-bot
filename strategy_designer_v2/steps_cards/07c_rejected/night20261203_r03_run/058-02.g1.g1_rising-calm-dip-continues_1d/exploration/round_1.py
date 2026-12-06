import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    # coin mean h-bar returns over all windows, non-overlapping grid
    coin_mean = {}
    for coin, wins in bars.items():
        for h in (1, 3, 5, 10):
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            ret = c.pct_change()
            vol30 = ret.rolling(30, min_periods=20).std()
            hi5 = c.rolling(5, min_periods=1).max()
            depth = (c - hi5) / hi5 / vol30
            r5past = c / c.shift(5) - 1
            r20past = c / c.shift(20) - 1
            dist_ma50 = c / c.rolling(50, min_periods=30).mean() - 1
            year = pd.to_datetime(df["timestamp"]).dt.year
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            n = len(df)
            for i in range(n):
                if not rc.iloc[i]:
                    continue
                d = {"coin": coin, "win": w, "pos": i, "year": year.iloc[i],
                     "depth": depth.iloc[i], "r5past": r5past.iloc[i] / vol30.iloc[i] if vol30.iloc[i] > 0 else np.nan,
                     "r20past": r20past.iloc[i], "ma50": dist_ma50.iloc[i],
                     "ts": str(df["timestamp"].iloc[i])[:10]}
                for h in (1, 3, 5, 10):
                    if i + h < n:
                        d[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - coin_mean[(coin, h)]
                        d[f"g{h}"] = (i % h == 0)
                    else:
                        d[f"x{h}"] = np.nan; d[f"g{h}"] = False
                rows.append(d)
    R = pd.DataFrame(rows)
    out = {}
    out["n rising calm coin-bars"] = len(R)
    out["coin means 5"] = pd.Series({k[0]: v for k, v in coin_mean.items() if k[1] == 5})

    def daytstat(sub, col):
        s = sub.groupby("ts")[col].sum()
        m = sub[col].mean()
        if len(s) < 3 or s.std() == 0:
            return m, np.nan, len(s)
        se = s.std(ddof=1) / np.sqrt(len(s)) * len(s) / len(sub)
        return m, m / se, len(s)

    # depth quintiles per horizon
    tab = []
    for h in (1, 3, 5, 10):
        sub = R[R[f"g{h}"]].dropna(subset=["depth", f"x{h}"]).copy()
        sub["q"] = pd.qcut(sub["depth"], 5, labels=False, duplicates="drop")
        for q, g in sub.groupby("q"):
            m, t, nd = daytstat(g, f"x{h}")
            tab.append({"h": h, "q(0=deepest)": q, "depth_mean": g["depth"].mean(), "mean_x%": 100 * m, "t": t, "days": nd, "n": len(g)})
        # correlation depth vs x
        rr = stats.spearmanr(sub["depth"], sub[f"x{h}"])
        tab.append({"h": h, "q(0=deepest)": "spearman", "depth_mean": rr.correlation, "mean_x%": np.nan, "t": np.nan, "days": np.nan, "n": len(sub)})
    out["depth quintiles by horizon (excess return)"] = pd.DataFrame(tab)

    # other situations, 5-bar
    sub = R[R["g5"]].dropna(subset=["x5"]).copy()
    tab = []
    for var in ("r5past", "r20past", "ma50"):
        s2 = sub.dropna(subset=[var]).copy()
        s2["q"] = pd.qcut(s2[var], 5, labels=False, duplicates="drop")
        for q, g in s2.groupby("q"):
            m, t, nd = daytstat(g, "x5")
            tab.append({"var": var, "q(0=lowest)": q, "var_mean": g[var].mean(), "mean_x5%": 100 * m, "t": t, "days": nd})
    out["other situations 5-bar"] = pd.DataFrame(tab)
    # by coin and year: dip (depth<0) cases 5-bar
    dips = sub[sub["depth"] < 0]
    bc = []
    for k, g in dips.groupby("coin"):
        m, t, nd = daytstat(g, "x5"); bc.append({"coin": k, "mean_x5%": 100 * m, "t": t, "days": nd})
    out["dips by coin"] = pd.DataFrame(bc)
    by = []
    for k, g in dips.groupby("year"):
        m, t, nd = daytstat(g, "x5"); by.append({"year": k, "mean_x5%": 100 * m, "t": t, "days": nd})
    out["dips by year"] = pd.DataFrame(by)
    at_high = sub[sub["depth"] >= 0]
    m, t, nd = daytstat(at_high, "x5")
    out["at 5d high x5"] = pd.Series({"mean%": 100 * m, "t": t, "days": nd})
    return out
