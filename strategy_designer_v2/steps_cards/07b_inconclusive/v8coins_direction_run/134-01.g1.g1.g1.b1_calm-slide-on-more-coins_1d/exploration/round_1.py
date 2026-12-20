import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # coin's normal drift per horizon: non-overlapping grid of all windows
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            z1 = r1 / vol
            slide = (c / c.shift(2) - 1) / (vol * np.sqrt(2))
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for t in range(len(b)):
                if t < 2 or pd.isna(z1.iloc[t - 2]):
                    continue
                if z1.iloc[t - 2] > -2 or b["regime_agitation"].iloc[t] != "calm":
                    continue
                rec = dict(coin=coin, window=w, day=day.iloc[t], t=t,
                           fallz=z1.iloc[t - 2], slide=slide.iloc[t],
                           fc=b["forecast"].iloc[t], trend=b["regime_trend"].iloc[t],
                           year=day.iloc[t].year)
                for h in H:
                    if t + h < len(b):
                        rec[f"ex{h}"] = -(c.iloc[t + h] / c.iloc[t] - 1 - drift[(coin, h)])
                    else:
                        rec[f"ex{h}"] = np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)

    def summ(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 2:
            return pd.Series(dict(n=len(g), days=g["day"].nunique() if len(g) else 0, mean=np.nan, t=np.nan))
        s = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        se = np.sqrt((s ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean=g[col].mean(), t=g[col].mean() / se if se > 0 else np.nan))

    out = {}
    df["grp"] = np.where(df["fc"] <= -2, "short_fc<=-2", np.where(df["slide"] < 0, "slide_fc>-2", "bounce"))
    out["by group, horizons"] = pd.concat({f"h{h}": df.groupby("grp").apply(lambda g: summ(g, f"ex{h}")) for h in H}, axis=1)
    df["slide_q"] = pd.qcut(df["slide"], 4, labels=["deepest", "q2", "q3", "bounce_high"])
    out["by slide quartile h10"] = df.groupby("slide_q").apply(lambda g: summ(g, "ex10"))
    out["by slide quartile h5"] = df.groupby("slide_q").apply(lambda g: summ(g, "ex5"))
    sh = df[df["fc"] <= -2]
    out["short cases by trend h10"] = sh.groupby("trend").apply(lambda g: summ(g, "ex10"))
    out["all cases by trend, slide<0 h10"] = df[df["slide"] < 0].groupby("trend").apply(lambda g: summ(g, "ex10"))
    out["short cases by coin h10"] = sh.groupby("coin").apply(lambda g: summ(g, "ex10"))
    out["short cases by year h10"] = sh.groupby("year").apply(lambda g: summ(g, "ex10"))
    d = df.dropna(subset=["ex10"])
    out["corr slide vs ex10 (all situation bars)"] = pd.Series(stats.spearmanr(d["slide"], d["ex10"])[:2], index=["rho", "p"])
    d2 = sh.dropna(subset=["ex10"])
    out["corr |fc| vs ex10 short cases"] = pd.Series(stats.spearmanr(d2["fc"].abs(), d2["ex10"])[:2], index=["rho", "p"])
    df["fall_q"] = pd.qcut(df["fallz"], 3, labels=["hardest", "mid", "mildest"])
    out["short cases by fall size h10"] = df[df["fc"] <= -2].groupby("fall_q").apply(lambda g: summ(g, "ex10"))
    return out
