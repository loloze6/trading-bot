import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    # coin drift per horizon over all windows (non-overlapping grid)
    H = [1, 3, 5, 10]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1))
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o, hi, lo, c = [df[k].values.astype(float) for k in ["open", "high", "low", "close"]]
            rng = hi - lo
            prev_c = np.r_[np.nan, c[:-1]]
            tr = np.maximum(rng, np.maximum(np.abs(hi - prev_c), np.abs(lo - prev_c)))
            atr = pd.Series(tr).rolling(20, min_periods=10).mean().shift(1).values
            loc = np.where(rng > 0, (c - lo) / rng, np.nan)
            lsh = np.minimum(o, c) - lo
            ret1 = c / prev_c - 1
            ret5p = c / np.r_[[np.nan] * 5, c[:-5]] - 1
            cc = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
            for i in range(len(df)):
                r = dict(coin=coin, w=w, i=i, cc=bool(cc.iloc[i]), loc=loc[i],
                         lsh_atr=lsh[i] / atr[i] if atr[i] > 0 else np.nan,
                         lsh_rng=lsh[i] / rng[i] if rng[i] > 0 else np.nan,
                         rng_atr=rng[i] / atr[i] if atr[i] > 0 else np.nan,
                         ret1=ret1[i], ret5p=ret5p[i], up=c[i] > o[i],
                         year=pd.Timestamp(df["timestamp"].iloc[i]).year)
                for h in H:
                    if i + h < len(df) and i % h == 0:
                        r[f"f{h}"] = c[i + h] / c[i] - 1
                        r[f"x{h}"] = r[f"f{h}"] - drift[(coin, h)][0]
                        r[f"s{h}"] = r[f"x{h}"] / drift[(coin, h)][1]
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    out["cc share"] = d["cc"].mean()
    ccd = d[d.cc]
    def summ(g, col):
        s = g[col].dropna()
        return pd.Series(dict(n=len(s), mean=s.mean(), t=s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan))
    for h in H:
        out[f"cc by lsh_atr quintile x{h}"] = ccd.assign(q=pd.qcut(ccd["lsh_atr"], 5, labels=False, duplicates="drop")).groupby("q").apply(lambda g: summ(g, f"x{h}"))
    for h in [1, 3, 5]:
        out[f"cc by loc quintile x{h}"] = ccd.assign(q=pd.qcut(ccd["loc"], 5, labels=False, duplicates="drop")).groupby("q").apply(lambda g: summ(g, f"x{h}"))
    out["all-regime lsh_atr quintile x3"] = d.assign(q=pd.qcut(d["lsh_atr"], 5, labels=False, duplicates="drop")).groupby("q").apply(lambda g: summ(g, "x3"))
    top = ccd[ccd["lsh_atr"] >= ccd["lsh_atr"].quantile(0.8)]
    out["top lsh cc by coin x3"] = top.groupby("coin").apply(lambda g: summ(g, "x3"))
    out["top lsh cc by year x3"] = top.groupby("year").apply(lambda g: summ(g, "x3"))
    out["top lsh cc by up/down day x3"] = top.groupby("up").apply(lambda g: summ(g, "x3"))
    out["top lsh cc by ret5p sign x3"] = top.assign(p=np.sign(top["ret5p"])).groupby("p").apply(lambda g: summ(g, "x3"))
    out["top lsh cc by rng_atr half x3"] = top.assign(p=top["rng_atr"] > top["rng_atr"].median()).groupby("p").apply(lambda g: summ(g, "x3"))
    out["corr cc lsh_atr vs x3,x5,x10"] = pd.Series({h: stats.spearmanr(ccd[["lsh_atr", f"x{h}"]].dropna()).correlation for h in [1,3,5,10]})
    return out
