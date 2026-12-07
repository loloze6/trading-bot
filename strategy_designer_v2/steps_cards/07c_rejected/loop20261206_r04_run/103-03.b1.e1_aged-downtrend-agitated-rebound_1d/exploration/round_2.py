import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            age = np.zeros(len(df)); run = 0
            for i in range(len(df)):
                run = run + 1 if fa[i] else 0
                age[i] = run
            # age counted from window start: flag if regime run began at window start (truncated)
            trunc = np.zeros(len(df), bool)
            for i in range(len(df)):
                if fa[i] and age[i] == i + 1: trunc[i] = True
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            hi = df["high"].values.astype(float); lo = df["low"].values.astype(float)
            ts = pd.to_datetime(df["timestamp"])
            for i in range(len(df)):
                r = {"coin": coin, "w": w, "i": i, "fa": bool(fa[i]), "age": age[i], "trunc": trunc[i],
                     "fc": fc[i], "year": ts.iloc[i].year, "day": ts.iloc[i].normalize(),
                     "dd20": c[i]/np.max(c[max(0,i-19):i+1])-1,
                     "sincelow": i-int(np.argmin(c[max(0,i-29):i+1]))-max(0,i-29) if i>=0 else np.nan}
                for h in (5, 10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < len(df) else np.nan
                rows.append(r)
    R = pd.DataFrame(rows)
    out["in-regime bars, forecast describe"] = R.loc[R.fa, "fc"].describe().round(3)
    out["share regime runs truncated at window start"] = float(R.loc[R.fa, "trunc"].mean())
    res = []
    for h in (5, 10, 20):
        g = R[R.i % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g.fa].dropna(subset=["ex"])
        for col in ["fc", "age", "dd20", "sincelow"]:
            ss = s.dropna(subset=[col])
            sl = stats.linregress(ss[col], ss["ex"])
            res.append({"h": h, "x": col, "n": len(ss), "days": ss["day"].nunique(),
                        "rho": stats.spearmanr(ss[col], ss["ex"])[0], "slope_t": sl.slope/sl.stderr})
        s = s.copy()
        try:
            s["fq"] = pd.qcut(s["fc"].rank(method="first"), 3, labels=["low", "mid", "high"])
            out[f"{h}d by forecast tercile"] = s.groupby("fq", observed=False).agg(
                n=("ex", "size"), ex=("ex", "mean"), tot=(f"f{h}", "mean"), fc=("fc", "mean")).round(4)
        except Exception as e:
            out[f"{h}d fq err"] = str(e)
        s["ab"] = pd.cut(s["age"], [0, 20, 40, 60, 100, 400])
        out[f"{h}d by regime-run age band"] = s.groupby("ab", observed=False).agg(
            n=("ex", "size"), ex=("ex", "mean"), tot=(f"f{h}", "mean")).round(4)
        s["dq"] = pd.qcut(s["dd20"], 3)
        out[f"{h}d by 20d drawdown tercile"] = s.groupby("dq", observed=False).agg(
            n=("ex", "size"), ex=("ex", "mean")).round(4)
    out["slopes"] = pd.DataFrame(res).round(3)
    # all-regime comparison at 5d
    g = R[R.i % 5 == 0].copy()
    drift = g.groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(drift)
    g["reg"] = np.where(g.fa, "FA", "other")
    out["5d FA vs other"] = g.groupby("reg")["ex"].agg(["count", "mean", "std"]).round(4)
    return out
