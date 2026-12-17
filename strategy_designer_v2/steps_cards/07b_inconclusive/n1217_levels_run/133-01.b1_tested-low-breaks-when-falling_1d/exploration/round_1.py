import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}; usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            f = df["forecast"].values
            n = len(df)
            seen = set()
            for i in range(n):
                if f[i] <= -2:
                    cell = i // 5
                    if cell in seen:
                        continue
                    seen.add(cell)
                    r = {"coin": coin, "win": w, "i": i, "fc": abs(f[i]),
                         "day": str(df["timestamp"].iloc[i])[:10],
                         "agit": df["regime_agitation"].iloc[i],
                         "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                         "ret5past": c[i] / c[i-5] - 1 if i >= 5 else np.nan}
                    for h in H:
                        if i + h < n:
                            r[f"u{h}"] = -(c[i+h]/c[i] - 1 - drift[(coin, h)])
                            r[f"t{h}"] = -(c[i+h]/c[i] - 1)
                            r[f"s{h}"] = r[f"u{h}"] / usual[(coin, h)]
                        else:
                            r[f"u{h}"] = np.nan; r[f"t{h}"] = np.nan; r[f"s{h}"] = np.nan
                    rows.append(r)
    d = pd.DataFrame(rows)

    def ct(x, col):
        x = x.dropna(subset=[col])
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean": np.nan, "t": np.nan, "days": 0})
        g = x.groupby("day")[col].sum() - x.groupby("day")[col].size() * x[col].mean()
        G = len(g)
        se = np.sqrt((g**2).sum() * G / (G - 1)) / len(x)
        return pd.Series({"n": len(x), "mean": x[col].mean(), "t": x[col].mean() / se if se > 0 else np.nan, "days": G})

    out = {}
    out["by_horizon_unusual"] = pd.DataFrame({h: ct(d, f"u{h}") for h in H}).T
    out["by_horizon_total"] = pd.DataFrame({h: ct(d, f"t{h}") for h in H}).T
    out["by_coin_u5"] = d.groupby("coin").apply(lambda x: ct(x, "u5"))
    out["by_agit_u5"] = d.groupby("agit").apply(lambda x: ct(x, "u5"))
    out["by_agit_u10"] = d.groupby("agit").apply(lambda x: ct(x, "u10"))
    out["by_year_u5"] = d.groupby("year").apply(lambda x: ct(x, "u5"))
    d["fq"] = pd.qcut(d["fc"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["by_fc_tercile_u5"] = d.groupby("fq").apply(lambda x: ct(x, "u5"))
    out["by_fc_tercile_u10"] = d.groupby("fq").apply(lambda x: ct(x, "u10"))
    d["pq"] = pd.qcut(d["ret5past"].rank(method="first"), 3, labels=["deepfall", "mid", "smallfall"])
    out["by_past5_u5"] = d.groupby("pq").apply(lambda x: ct(x, "u5"))
    out["fc_desc"] = d["fc"].describe()
    out["corr_fc_u5"] = float(d[["fc", "u5"]].dropna().corr().iloc[0, 1])
    return out
