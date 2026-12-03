import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 2, 3, 5]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values.astype(float)
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1))
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o, hi, lo, c = [df[k].values.astype(float) for k in ["open", "high", "low", "close"]]
            rng = hi - lo
            prev_c = np.r_[np.nan, c[:-1]]
            tr = np.maximum(rng, np.maximum(np.abs(hi - prev_c), np.abs(lo - prev_c)))
            atr = pd.Series(tr).rolling(20, min_periods=10).mean().shift(1).values
            sd = pd.Series(np.log(c / prev_c)).rolling(60, min_periods=20).std().shift(1).values
            lsh = np.minimum(o, c) - lo
            ret5p = c / np.r_[[np.nan] * 5, c[:-5]] - 1
            cc = ((df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")).values
            for i in range(len(df)):
                r = dict(coin=coin, w=w, i=i, cc=cc[i],
                         lsh_atr=lsh[i] / atr[i] if atr[i] > 0 else np.nan,
                         lsh_sd=(lsh[i] / c[i]) / sd[i] if sd[i] > 0 else np.nan,
                         ret5p=ret5p[i], ts=str(df["timestamp"].iloc[i])[:10],
                         year=pd.Timestamp(df["timestamp"].iloc[i]).year)
                for h in H:
                    if i + h < len(df) and i % h == 0:
                        f = c[i + h] / c[i] - 1
                        r[f"f{h}"] = f
                        r[f"x{h}"] = f - drift[(coin, h)][0]
                rows.append(r)
    d = pd.DataFrame(rows)
    ccd = d[d.cc].copy()
    out = {}
    def ct(g, col):
        s = g[[col, "ts"]].dropna()
        if len(s) < 3: return pd.Series(dict(n=len(s), days=0, mean=np.nan, t=np.nan, total=np.nan))
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["ts"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(s)
        tot = g[col.replace("x", "f")].dropna().mean()
        return pd.Series(dict(n=len(s), days=G, mean=m, t=m / se, total=tot))
    out["cc all-days excess (drift of regime)"] = pd.DataFrame({h: ct(ccd, f"x{h}") for h in H}).T
    out["non-cc all-days excess"] = pd.DataFrame({h: ct(d[~d.cc], f"x{h}") for h in H}).T
    for meas in ["lsh_atr", "lsh_sd"]:
        q = pd.qcut(ccd[meas], 5, labels=False, duplicates="drop")
        for h in [1, 2, 5]:
            out[f"cc {meas} quintile x{h}"] = ccd.assign(q=q).groupby("q").apply(lambda g: ct(g, f"x{h}"))
    # graded slope on lsh_sd, cc, per h
    sl = {}
    for h in H:
        s = ccd[["lsh_sd", f"x{h}"]].dropna()
        lr = stats.linregress(s["lsh_sd"], s[f"x{h}"])
        sl[h] = pd.Series(dict(n=len(s), slope=lr.slope, t=lr.slope / lr.stderr, spearman=stats.spearmanr(s).correlation))
    out["cc slope x_h on lsh_sd"] = pd.DataFrame(sl).T
    top = ccd[ccd["lsh_sd"] >= ccd["lsh_sd"].quantile(0.8)]
    out["top lsh_sd cc by prior 5d sign x2"] = top.assign(p=np.sign(top.ret5p)).groupby("p").apply(lambda g: ct(g, "x2"))
    out["top lsh_sd cc by prior 5d sign x5"] = top.assign(p=np.sign(top.ret5p)).groupby("p").apply(lambda g: ct(g, "x5"))
    out["top lsh_sd cc by coin x1"] = top.groupby("coin").apply(lambda g: ct(g, "x1"))
    out["top lsh_sd cc by year x1"] = top.groupby("year").apply(lambda g: ct(g, "x1"))
    # prior-5d-fall grading in cc: lsh_sd slope only among days after a 5d fall
    sub = ccd[ccd.ret5p < 0]
    sl2 = {}
    for h in [1, 2, 3, 5]:
        s = sub[["lsh_sd", f"x{h}"]].dropna()
        lr = stats.linregress(s["lsh_sd"], s[f"x{h}"])
        sl2[h] = pd.Series(dict(n=len(s), slope=lr.slope, t=lr.slope / lr.stderr))
    out["cc after 5d fall: slope x_h on lsh_sd"] = pd.DataFrame(sl2).T
    out["cc by prior 5d return quintile x3"] = ccd.assign(q=pd.qcut(ccd.ret5p, 5, labels=False)).groupby("q").apply(lambda g: ct(g, "x3"))
    return out
