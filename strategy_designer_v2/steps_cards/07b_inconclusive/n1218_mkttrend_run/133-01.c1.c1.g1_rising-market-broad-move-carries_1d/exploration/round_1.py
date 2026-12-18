import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            others = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    others.append(np.log(oc).diff())
            M = pd.concat([lr] + others, axis=1)
            mkt1 = M.mean(axis=1, skipna=True)
            npos = (M > 0).sum(axis=1); nval = M.notna().sum(axis=1)
            mkt3 = mkt1.rolling(3).sum()
            own3 = lr.rolling(3).sum()
            breadth3 = (M.rolling(3).sum() > 0).sum(axis=1) / M.rolling(3).sum().notna().sum(axis=1)
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "f": b["forecast"].astype(float), "trend": b["regime_trend"],
                              "agit": b["regime_agitation"], "mkt3": mkt3, "own3": own3,
                              "breadth3": breadth3})
            for h in [1, 3, 5, 10]:
                d[f"r{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # coin mean h-return over all windows on grid
    for h in [1, 3, 5, 10]:
        g = D[(D.pos % h == 0)]
        mu = g.groupby("coin")[f"r{h}"].mean()
        D[f"x{h}"] = D[f"r{h}"] - D["coin"].map(mu)
    case = D[(D.trend == "rising") & (D.f != 0)].copy()
    case["sgn"] = np.sign(case.f)
    case["gap"] = case.sgn * (case.mkt3 - case.own3)  # >0: coin lagged market
    out = {}
    def tday(sub, h, signed_by="fw"):
        s = sub[sub.pos % h == 0].dropna(subset=[f"x{h}"])
        if signed_by == "fw":
            v = s.f / 10 * s[f"x{h}"]
        else:
            v = s.sgn * s[f"x{h}"]
        ds = v.groupby(s.day).sum()
        n = len(ds)
        t = ds.mean() / (ds.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"cases": len(s), "days": n, "mean_signed_excess": (s.sgn * s[f"x{h}"]).mean(), "t": t})
    out["by_horizon"] = pd.DataFrame({h: tday(case, h) for h in [1, 3, 5, 10]}).T
    out["by_side_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("sgn")}).T
    out["by_agit_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("agit")}).T
    case["fq"] = pd.qcut(case.f.abs(), 3, labels=["small", "mid", "large"])
    out["by_fsize_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("fq")}).T
    case["gq"] = pd.qcut(case.gap, 3, labels=["ahead", "inline", "lagged"])
    out["by_gap_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("gq")}).T
    out["by_gap_h5"] = pd.DataFrame({k: tday(g, 5) for k, g in case.groupby("gq")}).T
    case["bq"] = pd.cut((case.breadth3 - 0.5).abs() * 2, [-0.01, 0.34, 0.67, 1.01], labels=["narrow", "mid", "broad"])
    out["by_breadth_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("bq")}).T
    out["by_year_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("year")}).T
    out["by_coin_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in case.groupby("coin")}).T
    # lagged & broad, by side
    lag = case[case.gq == "lagged"]
    out["lagged_by_side_h3"] = pd.DataFrame({k: tday(g, 3) for k, g in lag.groupby("sgn")}).T
    return out
