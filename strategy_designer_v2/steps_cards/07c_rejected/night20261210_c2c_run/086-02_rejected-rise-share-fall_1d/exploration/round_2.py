import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 2, 3, 5]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            o, hi, lo, c = df["open"].values, df["high"].values, df["low"].values, df["close"].values
            n = len(df)
            rng = hi - lo
            atr = pd.Series(rng / c).rolling(20, min_periods=10).mean().values
            rise = hi - o
            gb = np.where(rise > 0, np.clip((hi - c) / np.where(rise > 0, rise, 1), 0, 1), 0.0)
            us = (hi - np.maximum(o, c)) / c / atr
            body = (c - o) / c / atr
            r5 = pd.Series(c).pct_change(5).values
            r20 = pd.Series(c).pct_change(20).values
            vol20 = pd.Series(c).pct_change().rolling(20).std().values
            reg = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            for h in H:
                for i in range(0, n - h, h):
                    if not reg[i]:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, gb=gb[i], us=us[i], body=body[i],
                                     r5=r5[i] / vol20[i] if vol20[i] > 0 else np.nan,
                                     r20=r20[i], fwd=c[i + h] / c[i] - 1,
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    out = {}
    def tab(sub, key):
        g = sub.groupby(key)
        return pd.DataFrame({"n": g.size(), "mean_ex%": g["ex"].mean() * 100,
                             "mean_fwd%": g["fwd"].mean() * 100,
                             "t_ex": g["ex"].mean() / (g["ex"].std() / np.sqrt(g.size())),
                             "share_fwd<0": g["fwd"].apply(lambda x: (x < 0).mean())})
    for h in [1, 3]:
        s = d[d.h == h].dropna(subset=["r5"]).copy()
        s["r5q"] = pd.qcut(s.r5.rank(method="first"), 3, labels=False)
        s["gbhi"] = (s.gb >= 0.67).astype(int)
        out[f"h{h}_r5tercile_x_gbhigh"] = tab(s, ["r5q", "gbhi"])
        s2 = s.dropna(subset=["r20"]).copy()
        s2["r20q"] = pd.qcut(s2.r20.rank(method="first"), 3, labels=False)
        out[f"h{h}_r20tercile"] = tab(s2, "r20q")
        s3 = s.dropna(subset=["body"]).copy()
        s3["bq"] = pd.qcut(s3.body.rank(method="first"), 4, labels=False)
        out[f"h{h}_body_quart"] = tab(s3, "bq")
    s = d[d.h == 3].dropna(subset=["us", "r5"])
    for col in ["us", "gb", "r5", "body"]:
        ss = s.dropna(subset=[col])
        r = stats.linregress(ss[col], ss.ex)
        out[f"slope_h3_{col}"] = f"n={len(ss)} slope={r.slope:.4f} t={r.slope/r.stderr:.2f}"
    out["h3_by_coin_all_FA"] = tab(d[d.h == 3], "coin")
    out["h3_by_window_all_FA"] = tab(d[d.h == 3], "w")
    return out
