import numpy as np, pandas as pd
from scipy import stats

def _tday(df, col):
    x = df.dropna(subset=[col])
    n = len(x)
    if n < 3:
        return (np.nan, np.nan, 0)
    m = x[col].mean()
    dev = (x[col] - m).groupby(x["daykey"]).sum()
    se = np.sqrt((dev ** 2).sum()) / n
    return (m, m / se if se > 0 else np.nan, len(dev))

def explore(data):
    out = {}
    try:
        H = [1, 3, 5, 10, 20]
        drift = {}; usd = {}
        for coin, ws in data["bars"].items():
            for h in H:
                rs = []
                for w, b in ws.items():
                    c = b["close"].values.astype(float)
                    idx = np.arange(0, len(c) - h, h)
                    if len(idx):
                        rs += list(c[idx + h] / c[idx] - 1)
                drift[(coin, h)] = np.mean(rs) if rs else np.nan
                usd[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        rows = []
        for coin, ws in data["bars"].items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                f = pd.to_numeric(b["forecast"], errors="coerce").fillna(0).values
                c = b["close"].values.astype(float)
                tr = b["regime_trend"].values if "regime_trend" in b else np.array(["na"] * len(b))
                ag = b["regime_agitation"].values if "regime_agitation" in b else np.array(["na"] * len(b))
                seen = set(); low = 0.0
                for i in range(len(b)):
                    if f[i] >= 0:
                        low = 0.0; continue
                    s = -f[i]
                    if s - low >= 2:
                        cell = i // 5
                        if cell not in seen:
                            seen.add(cell)
                            r = {"coin": coin, "win": w,
                                 "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                                 "fabs": abs(f[i]), "trend": str(tr[i]), "agit": str(ag[i]),
                                 "daykey": str(b["timestamp"].iloc[i])[:10],
                                 "ret20": c[i] / c[i - 20] - 1 if i >= 20 else np.nan}
                            for h in H:
                                if i + h < len(b):
                                    r[f"u{h}"] = -(c[i + h] / c[i] - 1 - drift[(coin, h)])
                                    r[f"tot{h}"] = -(c[i + h] / c[i] - 1)
                            rows.append(r)
                        low = s
                    else:
                        low = min(low, s)
        df = pd.DataFrame(rows)
        out["n cases"] = len(df)
        out["fabs describe"] = df["fabs"].describe()
        hz = []
        for h in H:
            m, t, nd = _tday(df, f"u{h}")
            mt, tt, _ = _tday(df, f"tot{h}")
            hz.append({"h": h, "unusual": m, "t": t, "days": nd, "total": mt, "t_tot": tt})
        out["by horizon"] = pd.DataFrame(hz)

        def grp(col):
            res = []
            for k, g in df.groupby(col, observed=True):
                m, t, nd = _tday(g, "u5")
                m10, t10, _ = _tday(g, "u10")
                m20, t20, _ = _tday(g, "u20")
                res.append({col: k, "n": len(g), "u5": m, "t5": t, "u10": m10, "t10": t10, "u20": m20, "t20": t20})
            return pd.DataFrame(res)
        out["by coin"] = grp("coin")
        out["by year"] = grp("year")
        out["by trend"] = grp("trend")
        out["by agit"] = grp("agit")
        df["reg"] = df["trend"] + " " + df["agit"]
        out["by regime"] = grp("reg")
        df["fq"] = pd.qcut(df["fabs"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        out["by fabs tercile"] = grp("fq")
        x = df.dropna(subset=["u5"])
        out["spearman fabs-u5"] = float(stats.spearmanr(x["fabs"], x["u5"])[0])
        out["fabs n unique"] = int(df["fabs"].nunique())
        out["share fabs == median"] = float((df["fabs"] == df["fabs"].median()).mean())
        y = df.dropna(subset=["ret20"])
        y = y.assign(r20q=pd.qcut(y["ret20"].rank(method="first"), 3, labels=["fell most", "mid", "fell least/rose"]))
        res = []
        for k, g in y.groupby("r20q", observed=True):
            m, t, nd = _tday(g, "u5"); m10, t10, _ = _tday(g, "u10")
            res.append({"r20q": k, "n": len(g), "u5": m, "t5": t, "u10": m10, "t10": t10})
        out["by prior 20d return tercile"] = pd.DataFrame(res)
    except Exception as e:
        out["error"] = repr(e)
    return out
