import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    # coin mean h-bar return over all windows, non-overlapping grid
    def drift(coin, h):
        rs = []
        for w, df in bars[coin].items():
            c = df["close"].values
            idx = np.arange(0, len(c) - h, h)
            rs.extend(c[idx + h] / c[idx] - 1)
        return np.nanmean(rs) if rs else np.nan
    rows = []
    for coin, wins in bars.items():
        d = {h: drift(coin, h) for h in (1, 3, 5, 10)}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            oc = df[[k for k in df.columns if k.startswith("other_close_")]].values.astype(float)
            n = len(c)
            for i in range(0, n, 3):
                f = df["forecast"].iloc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                s = np.sign(f)
                r = {"coin": coin, "w": w, "day": str(df["timestamp"].iloc[i])[:10],
                     "absf": abs(f), "side": "long" if s > 0 else "short",
                     "agit": df["regime_agitation"].iloc[i],
                     "year": str(df["timestamp"].iloc[i])[:4]}
                if i >= 3:
                    om = np.log(oc[i] / oc[i - 3])
                    om = om[np.isfinite(om)]
                    mk = om.mean() if len(om) else np.nan
                    r["breadth"] = np.mean(np.sign(om) == np.sign(mk)) if len(om) else np.nan
                    r["gap"] = (np.log(c[i] / c[i - 3]) - mk) * s
                for h in (1, 3, 5, 10):
                    if i + h < n:
                        r[f"u{h}"] = s * (c[i + h] / c[i] - 1 - d[h])
                rows.append(r)
    X = pd.DataFrame(rows)
    def summ(g, col="u3"):
        x = g[["day", col]].dropna()
        ds = x.groupby("day")[col].sum()
        D = len(ds)
        m = x[col].mean()
        se = np.sqrt((ds - ds.mean() * 0 - m * x.groupby("day")[col].count()).pow(2).sum() * D / (D - 1)) / len(x) if D > 1 else np.nan
        return pd.Series({"n": len(x), "days": D, "mean%": 100 * m, "t": m / se if se else np.nan})
    out = {}
    out["all_by_h"] = pd.DataFrame({h: summ(X, f"u{h}") for h in (1, 3, 5, 10)}).T
    out["by_side"] = X.groupby("side").apply(summ)
    out["by_agit"] = X.groupby("agit").apply(summ)
    X["fq"] = pd.qcut(X["absf"], 4, labels=False, duplicates="drop")
    out["by_absf_q"] = X.groupby("fq").apply(summ)
    X["bq"] = pd.qcut(X["breadth"], 3, labels=False, duplicates="drop")
    out["by_breadth_t"] = X.groupby("bq").apply(summ)
    X["gq"] = pd.qcut(X["gap"], 3, labels=False, duplicates="drop")
    out["by_gap_t"] = X.groupby("gq").apply(summ)
    out["by_coin"] = X.groupby("coin").apply(summ)
    out["by_year"] = X.groupby("year").apply(summ)
    out["side_x_agit"] = X.groupby(["side", "agit"]).apply(summ)
    return out
