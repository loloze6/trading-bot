import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift per horizon over all windows grid
        feats = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c, v = b.open, b.high, b.low, b.close, b.volume
            rng = (h - l)
            r20 = rng.rolling(20, min_periods=10).mean()
            b["lw"] = (np.minimum(o, c) - l) / r20
            b["uw"] = (h - np.maximum(o, c)) / r20
            b["body"] = (c - o) / r20
            b["width"] = rng / r20
            b["clv"] = (c - l) / rng.replace(0, np.nan)
            b["ret1"] = c.pct_change()
            b["ret5"] = c / c.shift(5) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["dhigh20"] = c / h.rolling(20, min_periods=10).max() - 1
            b["vol_ratio"] = v / v.rolling(20, min_periods=10).mean()
            b["rv20"] = b.ret1.rolling(20, min_periods=10).std()
            b["ret20_sc"] = b.ret20 / (b.rv20 * np.sqrt(20))
            b["ret5_sc"] = b.ret5 / (b.rv20 * np.sqrt(5))
            b["wd"] = pd.to_datetime(b.timestamp).dt.weekday
            b["inreg"] = (b.regime_trend == "rising") & (b.regime_agitation == "agitated")
            b["pos"] = np.arange(len(b))
            for H in (3, 10):
                b[f"f{H}"] = c.shift(-H) / c - 1
            b["coin"] = coin; b["win"] = w
            feats.append(b)
        cf = pd.concat(feats)
        for H in (3, 10):
            g = cf[(cf.pos % H == 0)]
            cf[f"drift{H}"] = g[f"f{H}"].mean()
            cf[f"sd{H}"] = g[f"f{H}"].std()
        rows.append(cf)
    A = pd.concat(rows, ignore_index=True)
    sig = ["lw","uw","body","width","clv","ret1","ret5_sc","ret20_sc","dhigh20","vol_ratio","rv20"]
    res = {}
    for H in (3, 10):
        G = A[(A.pos % H == 0) & A.inreg].dropna(subset=[f"f{H}"]).copy()
        G["ex"] = G[f"f{H}"] - G[f"drift{H}"]
        G["st"] = G["ex"] / G[f"sd{H}"]
        for s in sig:
            d = G.dropna(subset=[s])
            sl = stats.linregress(d[s], d["st"])
            q = pd.qcut(d[s].rank(method="first"), 3, labels=False)
            res[(H, s)] = {"n": len(d), "slope_t": sl.slope / sl.stderr, "corr": sl.rvalue,
                           "top3_ex": d.ex[q == 2].mean(), "bot3_ex": d.ex[q == 0].mean()}
        out[f"inreg_cases_H{H}"] = len(G)
        out[f"inreg_mean_ex_H{H}"] = G.ex.mean()
        out[f"weekday_H{H}"] = G.groupby("wd").ex.agg(["mean","count"])
    out["signals"] = pd.DataFrame(res).T
    # all bars in regime, next-day return by weekday and by sign of day
    R = A[A.inreg].dropna(subset=["f3"]).copy()
    R["nx"] = R.groupby(["coin","win"]).ret1.shift(-1)
    out["next_day_by_weekday"] = R.groupby("wd").nx.agg(["mean","count",lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    R["r1q"] = pd.qcut(R.ret1 / R.rv20, 5, labels=False)
    out["next_day_by_ret1_scaled_quint"] = R.groupby("r1q").nx.agg(["mean","count"])
    out["coins_inreg_bars"] = A[A.inreg].groupby("coin").size()
    out["by_window_inreg"] = A[A.inreg].groupby("win").size()
    return out
