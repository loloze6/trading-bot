import numpy as np, pandas as pd, json
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]
    def get_age(v):
        try:
            d = v if isinstance(v, dict) else (json.loads(v) if isinstance(v, str) else None)
            if d is None: return np.nan
            c = d.get("below_age", None)
            if isinstance(c, dict):
                return float(c.get("last_history_value", np.nan))
            return np.nan
        except Exception:
            return np.nan
    rows = []
    sample = None
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            age = np.zeros(len(df)); run = 0
            for i in range(len(df)):
                run = run + 1 if fa[i] else 0
                age[i] = run
            if "debug_info.components" in df.columns:
                if sample is None:
                    s = df["debug_info.components"].dropna()
                    sample = str(s.iloc[0])[:300] if len(s) else "none"
                bage = df["debug_info.components"].apply(get_age).values
            else:
                bage = np.full(len(df), np.nan)
            ts = pd.to_datetime(df["timestamp"])
            for i in range(len(df)):
                r = {"coin": coin, "w": w, "i": i, "fa": bool(fa[i]), "age": age[i],
                     "below": -bage[i] if not np.isnan(bage[i]) else np.nan,
                     "year": ts.iloc[i].year,
                     "ret20b": c[i]/c[i-20]-1 if i >= 20 else np.nan,
                     "ret5b": c[i]/c[i-5]-1 if i >= 5 else np.nan}
                for h in (1, 3, 5, 10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < len(df) else np.nan
                rows.append(r)
    R = pd.DataFrame(rows)
    out["component sample"] = sample
    out["below age non-null share in regime"] = float(R.loc[R.fa, "below"].notna().mean())
    res = []
    for h in (1, 3, 5, 10, 20):
        g = R[R.i % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g.fa].dropna(subset=["ex"])
        t = s["ex"].mean() / (s["ex"].std()/np.sqrt(len(s)))
        row = {"h": h, "n": len(s), "mean_ex%": 100*s["ex"].mean(), "t": t, "mean_tot%": 100*s[f"f{h}"].mean()}
        if s["below"].notna().sum() > 30:
            sb = s.dropna(subset=["below"])
            q = pd.qcut(sb["below"].rank(method="first"), 3, labels=["young", "mid", "old"])
            for lab in ["young", "mid", "old"]:
                ss = sb[q == lab]["ex"]
                row[f"{lab}_ex%"] = 100*ss.mean(); row[f"{lab}_t"] = ss.mean()/(ss.std()/np.sqrt(len(ss)))
        for col in ["below", "age", "ret20b", "ret5b"]:
            ss = s.dropna(subset=[col])
            row[f"rho_{col}"] = stats.spearmanr(ss[col], ss["ex"])[0] if len(ss) > 10 else np.nan
        res.append(row)
    out["by horizon, in regime"] = pd.DataFrame(res).round(3)
    g = R[(R.i % 5 == 0) & R.fa].copy()
    drift = R[R.i % 5 == 0].groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(drift)
    out["5d by coin"] = g.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["5d by year"] = g.groupby("year")["ex"].agg(["count", "mean"]).round(4)
    g["ageb"] = pd.cut(g["below"], [0, 40, 60, 90, 150, 400])
    out["5d by below-age band"] = g.groupby("ageb", observed=False)["ex"].agg(["count", "mean", "std"]).round(4)
    g["r20q"] = pd.qcut(g["ret20b"], 4)
    out["5d by past-20d return quartile"] = g.groupby("r20q", observed=False)["ex"].agg(["count", "mean", "std"]).round(4)
    g["r5q"] = pd.qcut(g["ret5b"], 4)
    out["5d by past-5d return quartile"] = g.groupby("r5q", observed=False)["ex"].agg(["count", "mean", "std"]).round(4)
    g10 = R[(R.i % 10 == 0) & R.fa].copy()
    d10 = R[R.i % 10 == 0].groupby("coin")["f10"].mean()
    g10["ex"] = g10["f10"] - g10["coin"].map(d10)
    g10["r20q"] = pd.qcut(g10["ret20b"], 4)
    out["10d by past-20d return quartile"] = g10.groupby("r20q", observed=False)["ex"].agg(["count", "mean", "std"]).round(4)
    g10["ageb"] = pd.cut(g10["below"], [0, 40, 60, 90, 150, 400])
    out["10d by below-age band"] = g10.groupby("ageb", observed=False)["ex"].agg(["count", "mean", "std"]).round(4)
    return out
