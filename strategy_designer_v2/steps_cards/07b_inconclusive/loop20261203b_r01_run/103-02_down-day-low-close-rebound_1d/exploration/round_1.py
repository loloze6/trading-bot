import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna().values)
        mu = np.concatenate(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=15).std()
            loc = (h - c) / (h - l).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            for k in (1, 2, 3, 5):
                b[f"f{k}"] = c.shift(-k) / c - 1 - k * mu
            df = pd.DataFrame({
                "coin": coin, "w": w, "year": ts.dt.year, "day": ts.dt.floor("D"),
                "r1": r1, "z": r1 / sd, "loc": loc,
                "fc": b["forecast"].astype(float),
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "f1": b["f1"], "f2": b["f2"], "f3": b["f3"], "f5": b["f5"]})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    reg = (d.tr == "choppy") & (d.ag == "agitated")
    dd = d[reg & (d.r1 < 0)].dropna(subset=["f1", "loc", "z"])

    def ct(s, days):
        g = s.groupby(days).sum()
        n = len(g)
        return pd.Series({"mean": s.mean(), "t_day": g.mean() / (g.std(ddof=1) / np.sqrt(n)) * 1 if n > 2 else np.nan, "n": len(s), "days": n})

    out = {}
    # by close-location tercile
    dd = dd.copy()
    dd["locq"] = pd.qcut(dd["loc"], 4, labels=["q1_nearhigh", "q2", "q3", "q4_nearlow"])
    dd["zq"] = pd.qcut(dd["z"], 4, labels=["z1_deepest", "z2", "z3", "z4_smallest"])
    out["by_loc_quartile"] = dd.groupby("locq").apply(lambda x: ct(x.f1, x.day))
    out["by_scaled_fall_quartile"] = dd.groupby("zq").apply(lambda x: ct(x.f1, x.day))
    out["loc_x_fall_mean_f1"] = dd.pivot_table(index="zq", columns="locq", values="f1", aggfunc="mean")
    out["loc_x_fall_count"] = dd.pivot_table(index="zq", columns="locq", values="f1", aggfunc="count")
    out["by_coin"] = dd.groupby("coin").apply(lambda x: ct(x.f1, x.day))
    out["by_year"] = dd.groupby("year").apply(lambda x: ct(x.f1, x.day))
    # horizons (overlapping cases, exploratory)
    hz = {}
    for k in (1, 2, 3, 5):
        s = dd.dropna(subset=[f"f{k}"])
        top = s[s["loc"] >= s["loc"].quantile(0.75)]
        deep = s[s["z"] <= s["z"].quantile(0.25)]
        hz[f"h{k}"] = pd.Series({"all": s[f"f{k}"].mean(), "t_all": ct(s[f"f{k}"], s.day)["t_day"],
                                 "nearlow_q4": top[f"f{k}"].mean(), "t_q4": ct(top[f"f{k}"], top.day)["t_day"],
                                 "deep_z1": deep[f"f{k}"].mean(), "t_z1": ct(deep[f"f{k}"], deep.day)["t_day"]})
    out["horizons"] = pd.DataFrame(hz).T
    # correlations / rank correlations
    out["spearman_loc_f1"] = float(stats.spearmanr(dd["loc"], dd.f1).correlation)
    out["spearman_z_f1"] = float(stats.spearmanr(dd["z"], dd.f1).correlation)
    # up days / all regime days comparison
    ud = d[reg & (d.r1 >= 0)].dropna(subset=["f1"])
    out["regime_up_vs_down"] = pd.DataFrame({"down": ct(dd.f1, dd.day), "up": ct(ud.f1, ud.day)})
    # deep falls outside regime
    oth = d[~reg & (d.r1 < 0)].dropna(subset=["f1", "z", "loc"]).copy()
    oth["zq"] = pd.qcut(oth["z"], 4, labels=["z1_deepest", "z2", "z3", "z4_smallest"])
    out["outside_regime_by_fall"] = oth.groupby("zq").apply(lambda x: ct(x.f1, x.day))
    return out
