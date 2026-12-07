import pandas as pd, numpy as np
from scipy import stats

def clustered_t(x, y, days):
    x = np.asarray(x, float); y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(x)), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta
    XtXi = np.linalg.inv(X.T @ X)
    meat = np.zeros((2, 2))
    d = pd.Series(days).astype(str).values
    for g in np.unique(d):
        m = d == g
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    G = len(np.unique(d)); n = len(x)
    V = XtXi @ meat @ XtXi * (G / (G - 1)) * ((n - 1) / (n - 2))
    return beta[1], beta[1] / np.sqrt(V[1, 1]), G

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            raw = np.full(len(b), np.nan)
            if "debug_info.components" in b.columns:
                for i, v in enumerate(b["debug_info.components"].values):
                    try:
                        if isinstance(v, str):
                            import json, ast
                            try: v = json.loads(v)
                            except Exception: v = ast.literal_eval(v)
                        raw[i] = float(v["stretch_age"]["last_history_value"])
                    except Exception:
                        pass
            fc = b["forecast"].astype(float).values
            ts = pd.to_datetime(b["timestamp"])
            for h in (5, 10, 20):
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, fa=fa[i], raw=raw[i], fc=fc[i],
                                     ret=c[i + h] / c[i] - 1, day=ts.iloc[i].date(), year=ts.iloc[i].year))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    out = {}
    s = df[df.fa]
    out["raw_vs_fc"] = s[s.h == 5][["raw", "fc"]].describe().round(2)
    out["corr_raw_fc_h5"] = float(s[s.h == 5][["raw", "fc"]].corr().iloc[0, 1])
    res = []
    for h in (5, 10, 20):
        t = s[s.h == h]
        for name in ("raw", "fc"):
            u = t.dropna(subset=[name])
            u = u[u.fc > 0] if name == "fc" else u
            if len(u) > 5:
                b1, tt, G = clustered_t(u[name], u["ex"], u["day"])
                res.append(dict(h=h, x=name, n=len(u), days=G, slope=b1, t=tt, mean_ex=u.ex.mean()))
    out["clustered_slopes"] = pd.DataFrame(res).round(4)
    t5 = s[(s.h == 5)].dropna(subset=["raw"])
    t5 = t5.assign(rb=pd.qcut(t5.raw, 4, duplicates="drop"))
    out["h5_by_raw_q"] = t5.groupby("rb").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_ret=("ret", "mean")).round(4)
    t5 = t5.assign(fb=pd.cut(t5.fc, [-0.1, 0, 5, 10, 15, 20.1]))
    out["h5_by_fc"] = t5.groupby("fb").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_raw=("raw", "mean")).round(4)
    # per year at h5: correlation of raw with ex
    out["h5_year"] = t5.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), mean_ex=g.ex.mean(),
                       corr=np.corrcoef(g.raw, g.ex)[0, 1] if len(g) > 3 else np.nan))).round(4)
    out["h5_coin"] = t5.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), mean_ex=g.ex.mean(),
                       corr=np.corrcoef(g.raw, g.ex)[0, 1] if len(g) > 3 else np.nan))).round(4)
    return out
