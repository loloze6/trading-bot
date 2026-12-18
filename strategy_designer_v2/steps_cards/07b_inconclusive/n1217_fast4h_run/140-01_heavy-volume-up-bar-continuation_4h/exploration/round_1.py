import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [3, 6, 12, 18, 36]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        # normal drift per horizon: non-overlapping grid over all windows
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float)
            v = df["volume"].values.astype(float)
            n = len(c)
            ret1 = np.full(n, np.nan); ret1[1:] = c[1:] / c[:-1] - 1
            vm = pd.Series(v).shift(1).rolling(30, min_periods=30).mean().values
            vr = v / vm
            sig = (ret1 > 0) & (vr >= 1.5)
            cell = np.arange(n) // 6
            seen = set()
            ts = pd.to_datetime(df["timestamp"])
            hi20 = pd.Series(df["high"].values).shift(1).rolling(30, min_periods=30).max().values
            for i in np.where(sig)[0]:
                if cell[i] in seen:
                    continue
                seen.add(cell[i])
                r = {"coin": coin, "win": w, "day": ts.iloc[i].normalize(), "year": ts.iloc[i].year,
                     "hour": ts.iloc[i].hour, "lvr": np.log(vr[i]), "ret1": ret1[i],
                     "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                     "brk": c[i] > hi20[i] if not np.isnan(hi20[i]) else np.nan}
                for h in H:
                    if i + h < n:
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[(coin, h)]
                        r[f"s{h}"] = r[f"x{h}"] / usual[(coin, h)]
                    else:
                        r[f"x{h}"] = np.nan; r[f"s{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def ct(g, col):
        g = g.dropna(subset=[col])
        N = len(g)
        if N < 10: return pd.Series({"n": N, "mean%": np.nan, "t": np.nan})
        m = g[col].mean()
        S = (g[col] - m).groupby(g["day"]).sum()
        D = len(S)
        se = np.sqrt(D / max(D - 1, 1) * (S ** 2).sum()) / N
        return pd.Series({"n": N, "days": D, "mean%": 100 * m, "t": m / se})

    out = {}
    out["by horizon"] = pd.DataFrame({h: ct(d, f"x{h}") for h in H}).T
    d["vrq"] = pd.qcut(d["lvr"], 5, labels=False)
    out["by vol quintile x6"] = d.groupby("vrq").apply(lambda g: ct(g, "x6"))
    out["by vol quintile x18"] = d.groupby("vrq").apply(lambda g: ct(g, "x18"))
    d["rq"] = pd.qcut(d["ret1"], 5, labels=False)
    out["by bar-return quintile x6"] = d.groupby("rq").apply(lambda g: ct(g, "x6"))
    out["by trend x6"] = d.groupby("trend").apply(lambda g: ct(g, "x6"))
    out["by agit x6"] = d.groupby("agit").apply(lambda g: ct(g, "x6"))
    out["by trend+agit x6"] = d.groupby(["trend", "agit"]).apply(lambda g: ct(g, "x6"))
    out["by coin x6"] = d.groupby("coin").apply(lambda g: ct(g, "x6"))
    out["by year x6"] = d.groupby("year").apply(lambda g: ct(g, "x6"))
    out["by breakout x6"] = d.groupby("brk").apply(lambda g: ct(g, "x6"))
    dd = d.dropna(subset=["x6"])
    sl = stats.linregress(dd["lvr"], dd["x6"])
    out["slope x6 on lvr"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(dd)}"
    out["strength s6 mean"] = float(dd["s6"].mean())
    return out
