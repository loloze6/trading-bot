import numpy as np, pandas as pd, ast, json
from scipy import stats

def _comp(v, key):
    d = v
    if isinstance(v, str):
        try: d = json.loads(v)
        except Exception:
            try: d = ast.literal_eval(v)
            except Exception: return np.nan
    if not isinstance(d, dict): return np.nan
    t = d.get(key)
    if isinstance(t, dict):
        x = t.get('last_history_value', np.nan)
        try: return float(x)
        except Exception: return np.nan
    return np.nan

def _tday(df, col):
    g = df.dropna(subset=[col]).groupby("daykey")[col]
    n = len(df.dropna(subset=[col]))
    if n < 3: return (np.nan, np.nan, 0)
    m = df[col].dropna().mean()
    dev = (df.dropna(subset=[col]).assign(d=lambda x: x[col]-m)).groupby("daykey")["d"].sum()
    se = np.sqrt((dev**2).sum()) / n
    return (m, m/se if se > 0 else np.nan, len(dev))

def explore(data):
    H = [1, 3, 5, 10, 20]
    drift = {}; usd = {}
    for coin, ws in data["bars"].items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                if len(idx): rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usd[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            touch = b["debug_info.components"].apply(lambda v: _comp(v, "touch")).values
            seen = set(); low = 0.0
            for i in range(len(b)):
                if f[i] >= 0:
                    low = 0.0; continue
                s = -f[i]
                if s - low >= 2:
                    cell = i // 5
                    if cell not in seen:
                        seen.add(cell)
                        r = {"coin": coin, "win": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                             "fabs": abs(f[i]), "touch": touch[i],
                             "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                             "daykey": str(b["timestamp"].iloc[i])[:10],
                             "ret20": c[i]/c[i-20]-1 if i >= 20 else np.nan}
                        for h in H:
                            if i + h < len(b):
                                r[f"u{h}"] = -(c[i+h]/c[i]-1 - drift[(coin, h)])
                                r[f"tot{h}"] = -(c[i+h]/c[i]-1)
                        rows.append(r)
                    low = s
                else:
                    low = min(low, s)
    df = pd.DataFrame(rows)
    out = {}
    out["n cases"] = len(df)
    out["fabs describe"] = df["fabs"].describe()
    out["touch describe"] = df["touch"].describe()
    hz = []
    for h in H:
        m, t, nd = _tday(df, f"u{h}")
        mt, tt, _ = _tday(df, f"tot{h}")
        hz.append({"h": h, "unusual": m, "t": t, "days": nd, "total": mt, "t_tot": tt})
    out["by horizon"] = pd.DataFrame(hz)
    def grp(col):
        res = []
        for k, g in df.groupby(col):
            m, t, nd = _tday(g, "u5")
            m10, t10, _ = _tday(g, "u10")
            res.append({col: k, "n": len(g), "u5": m, "t5": t, "u10": m10, "t10": t10})
        return pd.DataFrame(res)
    out["by coin"] = grp("coin")
    out["by year"] = grp("year")
    out["by trend"] = grp("trend")
    out["by agit"] = grp("agit")
    df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
    out["by regime"] = grp("reg")
    df["fq"] = pd.qcut(df["fabs"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["by fabs tercile"] = grp("fq")
    if df["touch"].notna().sum() > 30:
        df["tq"] = pd.qcut(df["touch"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        out["by touch tercile"] = grp("tq")
        x = df.dropna(subset=["touch", "u5"])
        out["spearman touch-u5"] = stats.spearmanr(x["touch"], x["u5"])[0]
    x = df.dropna(subset=["fabs", "u5"])
    out["spearman fabs-u5"] = stats.spearmanr(x["fabs"], x["u5"])[0]
    df["r20q"] = pd.qcut(df["ret20"].rank(method="first"), 3, labels=["fell most", "mid", "fell least/rose"])
    out["by prior 20d return tercile"] = grp("r20q")
    return out
