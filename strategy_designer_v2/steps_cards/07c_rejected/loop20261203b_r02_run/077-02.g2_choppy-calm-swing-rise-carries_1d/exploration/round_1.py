import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        # coin drift per horizon on non-overlapping grid, all windows
        for h in (1, 3, 7, 14):
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rr), np.std(rr, ddof=1))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            ret14 = c / c.shift(14) - 1
            z = ret14 / (vol * np.sqrt(14))
            ret5 = c / c.shift(5) - 1
            z5 = ret5 / (vol * np.sqrt(5))
            ret30 = c / c.shift(30) - 1
            z30 = ret30 / (vol * np.sqrt(30))
            cc = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            n = len(df)
            for i in range(0, n, 7):
                if not cc.iloc[i] or pd.isna(z.iloc[i]):
                    continue
                row = dict(coin=coin, w=w, year=yr.iloc[i], day=day.iloc[i], z=z.iloc[i],
                           z5=z5.iloc[i], z30=z30.iloc[i], fc=df["forecast"].iloc[i],
                           ma_pos=np.nan)
                for h in (1, 3, 7, 14):
                    if i + h < n:
                        rt = c.iloc[i + h] / c.iloc[i] - 1
                        row[f"r{h}"] = rt
                        row[f"u{h}"] = rt - drift[(coin, h)][0]
                rows.append(row)
    d = pd.DataFrame(rows)
    out = {}
    out["n cases grid choppy calm"] = len(d)
    def tday(s, days):
        g = pd.DataFrame({"s": s, "d": days}).dropna().groupby("d")["s"].sum()
        x = s.dropna()
        if len(x) < 3: return np.nan
        G = len(g)
        se = np.sqrt((g - g.mean() * 0 - (x.mean() * pd.DataFrame({"s": s, "d": days}).dropna().groupby("d").size())).pow(2).sum() * G / (G - 1)) / len(x)
        return x.mean() / se
    d["q"] = pd.qcut(d["z"], 5, labels=False)
    tab = []
    for q, g in d.groupby("q"):
        r = {"q": q, "n": len(g), "z_mean": g["z"].mean()}
        for h in (1, 3, 7, 14):
            r[f"u{h}%"] = 100 * g[f"u{h}"].mean()
            r[f"t{h}"] = tday(g[f"u{h}"], g["day"])
        tab.append(r)
    out["by quintile of z14 (all signs)"] = pd.DataFrame(tab).round(3)
    for name in ("z5", "z30"):
        d["qq"] = pd.qcut(d[name], 5, labels=False)
        tab = []
        for q, g in d.groupby("qq"):
            r = {"q": q, "n": len(g), "z_mean": g[name].mean()}
            for h in (3, 7, 14):
                r[f"u{h}%"] = 100 * g[f"u{h}"].mean()
                r[f"t{h}"] = tday(g[f"u{h}"], g["day"])
            tab.append(r)
        out[f"by quintile of {name}"] = pd.DataFrame(tab).round(3)
    corr = {}
    for x in ("z", "z5", "z30"):
        for h in (3, 7, 14):
            s = d[[x, f"u{h}"]].dropna()
            rho, p = stats.spearmanr(s[x], s[f"u{h}"])
            corr[f"{x}->u{h}"] = round(rho, 3)
    out["spearman"] = pd.Series(corr)
    pos = d[d["z"] > 0]
    out["z>0 by coin u7"] = pos.groupby("coin").agg(n=("u7", "size"), u7=("u7", "mean"), z=("z","mean")).round(4)
    out["z>0 by year u7"] = pos.groupby("year").agg(n=("u7", "size"), u7=("u7", "mean")).round(4)
    neg = d[d["z"] < 0]
    out["z<0 by coin u7"] = neg.groupby("coin").agg(n=("u7", "size"), u7=("u7", "mean")).round(4)
    out["z<0 by year u7"] = neg.groupby("year").agg(n=("u7", "size"), u7=("u7", "mean")).round(4)
    return out
