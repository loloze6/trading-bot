import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [3, 5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]; rng = (b["high"] - b["low"]) / b["close"]
            vm = v.shift(1).rolling(90, min_periods=20).mean()
            rm = rng.shift(1).rolling(90, min_periods=20).mean()
            day = (v / vm) * (rng / rm)
            clim = day.rolling(20, min_periods=10).max()
            r20 = c / c.shift(20) - 1
            n = len(b)
            for h in [5, 10]:
                for i in range(0, n, h):
                    if b.loc[i, "regime_trend"] != "falling":
                        continue
                    if not (i + h < n) or pd.isna(r20[i]):
                        continue
                    rows.append(dict(h=h, coin=coin, win=w, r20=r20[i], clim=clim[i],
                                     agit=b.loc[i, "regime_agitation"],
                                     year=pd.Timestamp(b.loc[i, "timestamp"]).year,
                                     day=str(pd.Timestamp(b.loc[i, "timestamp"]).date()),
                                     x=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     tot=c[i + h] / c[i] - 1))
    df = pd.DataFrame(rows)
    def ct(s, dcol):
        g = pd.DataFrame({"x": s.values, "d": dcol.values}).groupby("d")["x"]
        m = s.mean(); dev = (s - m)
        sums = pd.DataFrame({"e": dev.values, "d": dcol.values}).groupby("d")["e"].sum()
        se = np.sqrt((sums ** 2).sum()) / len(s)
        return m / se if se > 0 else np.nan
    def summ(g):
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean%": 100 * g["x"].mean(),
                          "tot%": 100 * g["tot"].mean(), "t_day": ct(g["x"], g["day"])})
    out = {}
    for h in [5, 10]:
        d = df[df.h == h]
        fell = d[d.r20 < 0].copy()
        fell["fallq"] = pd.qcut(fell["r20"], 3, labels=["deep", "mid", "shallow"])
        out[f"h{h}_fell_agit_x_depth"] = fell.groupby(["agit", "fallq"]).apply(summ)
        out[f"h{h}_fell_agit"] = fell.groupby("agit").apply(summ)
        out[f"h{h}_all_agit"] = d.groupby("agit").apply(summ)
        cal = fell[fell.agit == "calm"]
        out[f"h{h}_calm_fell_by_window"] = cal.groupby("win").apply(summ)
        out[f"h{h}_calm_spearman_r20_x"] = round(stats.spearmanr(cal.r20, cal.x)[0], 4)
        ag = fell[fell.agit == "agitated"]
        out[f"h{h}_agit_fell_by_window"] = ag.groupby("win").apply(summ)
        out[f"h{h}_agit_spearman_r20_x"] = round(stats.spearmanr(ag.r20, ag.x)[0], 4)
        cal = cal.dropna(subset=["clim"]).copy()
        cal["climq"] = pd.qcut(cal["clim"], 3, labels=["small", "mid", "big"])
        out[f"h{h}_calm_fell_by_climax"] = cal.groupby("climq").apply(summ)
    return out
