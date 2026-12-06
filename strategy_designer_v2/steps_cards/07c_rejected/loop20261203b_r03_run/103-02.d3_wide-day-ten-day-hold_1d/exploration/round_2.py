import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [2, 3, 4, 5, 7]
    rows = []
    drift = {}; usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; hi = df["high"]; lo = df["low"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            width = ((hi - lo) / c) / sd20
            wz = (width - width.rolling(60, min_periods=20).mean()) / width.rolling(60, min_periods=20).std()
            ts = pd.to_datetime(df["timestamp"])
            n = len(df)
            for i in range(n):
                rec = dict(coin=coin, w=w, pos=i, width=width.iloc[i], wz=wz.iloc[i], r1=r1.iloc[i],
                           trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                           year=ts.iloc[i].year, wd=ts.iloc[i].weekday())
                for h in H:
                    rec[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    for h in H:
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(lambda k: drift[(k, h)])
        d[f"s{h}"] = d[f"x{h}"] / d["coin"].map(lambda k: usual[(k, h)])
    ra = d[(d.trend == "rising") & (d.agit == "agitated") & d.width.notna()].copy()
    ra["wq"] = ra.groupby("coin")["width"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["narrow", "mid", "wide"]))
    ra["wrank"] = ra.groupby("coin")["width"].rank(pct=True)
    out = {}
    tab = []
    for h in H:
        g = ra[(ra.pos % h == 0)].dropna(subset=[f"x{h}"])
        for var in ["width", "wrank", "wz"]:
            gg = g.dropna(subset=[var])
            sl = stats.linregress(gg[var], gg[f"x{h}"])
            tab.append(dict(h=h, var=var, n=len(gg), slope=sl.slope, t=sl.slope / sl.stderr))
        w = g[g.wq == "wide"]; nn = g[g.wq == "narrow"]
        tt = stats.ttest_ind(w[f"x{h}"], nn[f"x{h}"], equal_var=False)
        tab.append(dict(h=h, var="wide-narrow", n=len(w) + len(nn), slope=w[f"x{h}"].mean() - nn[f"x{h}"].mean(), t=tt.statistic))
        tab.append(dict(h=h, var="wide strength s", n=len(w), slope=w[f"s{h}"].mean(), t=w[f"s{h}"].mean() / (w[f"s{h}"].std(ddof=1) / np.sqrt(len(w)))))
        tab.append(dict(h=h, var="wide total", n=len(w), slope=w[f"f{h}"].mean(), t=np.nan))
    out["slopes and spreads by horizon (grid)"] = pd.DataFrame(tab)
    # robustness h=3 across grid offsets (each offset its own non-overlapping grid)
    off = []
    for o in range(3):
        g = ra[(ra.pos % 3 == o)].dropna(subset=["x3"])
        sl = stats.linregress(g["width"], g["x3"])
        w = g[g.wq == "wide"]; nn = g[g.wq == "narrow"]
        off.append(dict(offset=o, n=len(g), slope_t=sl.slope / sl.stderr, wide=w.x3.mean(), narrow=nn.x3.mean()))
    out["h3 by grid offset"] = pd.DataFrame(off)
    g = ra[ra.pos % 3 == 0].dropna(subset=["x3"]).copy()
    g["updown"] = np.where(g.r1 > 0, "up", "down")
    out["h3 coin x width"] = g.groupby(["coin", "wq"])["x3"].agg(["count", "mean"]).unstack()
    out["h3 year x width"] = g.groupby(["year", "wq"])["x3"].agg(["count", "mean"]).unstack()
    out["h3 window-count x width"] = g.groupby("wq")["w"].nunique()
    # slope within up and down days at h3
    sl_ud = []
    for ud, gg in g.groupby("updown"):
        sl = stats.linregress(gg["width"], gg["x3"])
        sl_ud.append(dict(updown=ud, n=len(gg), slope=sl.slope, t=sl.slope / sl.stderr))
    out["h3 slope by up/down"] = pd.DataFrame(sl_ud)
    # width quintiles h3, all offsets pooled (info, overlapping)
    ra["wq5"] = ra.groupby("coin")["width"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["h3 quintile all bars (overlapping, info)"] = ra.groupby("wq5")[["x2", "x3", "x4", "x5"]].mean()
    # outside the regime, for contrast at h3
    oth = d[~((d.trend == "rising") & (d.agit == "agitated")) & d.width.notna() & (d.pos % 3 == 0)].dropna(subset=["x3"])
    sl = stats.linregress(oth["width"], oth["x3"])
    out["h3 slope outside regime"] = pd.DataFrame([dict(n=len(oth), slope=sl.slope, t=sl.slope / sl.stderr)])
    return out
