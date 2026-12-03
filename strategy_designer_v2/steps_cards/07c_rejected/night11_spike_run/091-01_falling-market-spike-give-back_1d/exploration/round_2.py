import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in [1, 2, 3]:
            vals = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = pd.Series(c).pct_change()
            sd = r.rolling(30, min_periods=15).std()
            z = (r / sd).values
            ret30 = pd.Series(c).pct_change(30).values
            fall = (b["regime"] == "unknown").values
            yrs = pd.to_datetime(b["timestamp"]).dt.year.values
            n = len(c)
            for i in range(n):
                rec = {"coin": coin, "win": w, "pos": i, "z": z[i], "fall": fall[i],
                       "ret30": ret30[i], "year": yrs[i]}
                if i + 1 < n:
                    rec["f1"] = c[i+1]/c[i]-1-drift[(coin,1)]
                if i + 3 < n:
                    rec["f3"] = c[i+3]/c[i]-1-drift[(coin,3)]
                    rec["d23"] = c[i+3]/c[i+1]-1-drift[(coin,2)]
                rows.append(rec)
    df = pd.DataFrame(rows)
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100*x.mean(),
                          "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    bins = [0, 0.5, 1, 1.5, 2, 20]
    # 1-day on every bar (non-overlapping for h=1)
    fu = df[df["fall"] & (df["z"] > 0)].copy()
    fu["zb"] = pd.cut(fu["z"], bins)
    out["falling up: next 1d unusual by z (long sign)"] = fu.groupby("zb").apply(lambda g: summ(g, "f1"))
    g3 = fu[fu["pos"] % 3 == 0]
    out["falling up: days 2-3 unusual by z (grid 3)"] = g3.groupby("zb").apply(lambda g: summ(g, "d23"))
    nfu = df[(~df["fall"]) & (df["z"] > 0)].copy()
    nfu["zb"] = pd.cut(nfu["z"], bins)
    out["non-falling up: next 1d by z"] = nfu.groupby("zb").apply(lambda g: summ(g, "f1"))
    fd = df[df["fall"] & (df["z"] < 0)].copy()
    fd["zb"] = pd.cut(-fd["z"], bins)
    out["falling down: next 1d by |z| (long sign)"] = fd.groupby("zb").apply(lambda g: summ(g, "f1"))
    out["falling down |z|>1.5 next1d by coin"] = fd[-fd["z"] > 1.5].groupby("coin").apply(lambda g: summ(g, "f1"))
    out["falling down |z|>1.5 next1d by year"] = fd[-fd["z"] > 1.5].groupby("year").apply(lambda g: summ(g, "f1"))
    out["falling up z in (0,1.5] next1d by coin"] = fu[fu["z"] <= 1.5].groupby("coin").apply(lambda g: summ(g, "f1"))
    out["falling up z in (0,1.5] next1d by year"] = fu[fu["z"] <= 1.5].groupby("year").apply(lambda g: summ(g, "f1"))
    # month-down (30d) definition
    m30 = df[(df["ret30"] < -0.10) & (df["z"] > 0) & (df["pos"] % 3 == 0)].copy()
    m30["zb"] = pd.cut(m30["z"], bins)
    out["30d-down up days: 3d unusual by z"] = m30.groupby("zb").apply(lambda g: summ(g, "f3"))
    m1 = df[(df["ret30"] < -0.10) & (df["z"] > 0)].copy()
    m1["zb"] = pd.cut(m1["z"], bins)
    out["30d-down up days: 1d unusual by z"] = m1.groupby("zb").apply(lambda g: summ(g, "f1"))
    out["spearman falling up z vs f1"] = float(stats.spearmanr(fu["z"], fu["f1"], nan_policy="omit")[0])
    out["spearman falling down |z| vs f1"] = float(stats.spearmanr(-fd["z"], fd["f1"], nan_policy="omit")[0])
    return out
