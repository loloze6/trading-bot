import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            z = r / sd
            rng = (b["high"] - b["low"]).astype(float)
            loc = ((c - b["low"]) / rng.replace(0, np.nan))
            fwd1 = c.shift(-1) / c - 1
            fwd2 = c.shift(-2) / c - 1
            reg = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            pos = b["postRebalance_current_allocation"].astype(float)
            fc = b["forecast"].astype(float)
            d = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "r": r, "z": z, "loc": loc,
                              "fwd1": fwd1, "fwd2": fwd2, "reg": reg, "pos": pos, "fc": fc,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "year": pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["drift1"] = df.groupby("coin")["fwd1"].transform("mean")
    df["ex1"] = df["fwd1"] - df["drift1"]
    # 2-day grid: even positions only
    df2 = df[df.i % 2 == 0].copy()
    df2["drift2"] = df2.groupby("coin")["fwd2"].transform("mean")
    df2["ex2"] = df2["fwd2"] - df2["drift2"]
    out = {}

    def daytt(g, col):
        g = g.dropna(subset=[col])
        s = g.groupby("day")[col].sum()
        n = len(s)
        return pd.Series({"cases": len(g), "days": n, "mean%": g[col].mean() * 100,
                          "t_day": s.mean() / (s.std() / np.sqrt(n)) if n > 2 else np.nan})

    res = []
    for reg in ["falling agitated", "falling calm", "choppy agitated", "rising agitated", "rising calm", "choppy calm"]:
        for lab, cond in [("z<-1", lambda x: x.z < -1), ("-1<z<0", lambda x: (x.z >= -1) & (x.z < 0)), ("z>=0", lambda x: x.z >= 0)]:
            g = df[(df.reg == reg)]
            g = g[cond(g)]
            s1 = daytt(g, "ex1")
            g2 = df2[(df2.reg == reg)]
            g2 = g2[cond(g2)]
            s2 = daytt(g2, "ex2")
            res.append((reg, lab, s1["cases"], s1["mean%"], s1["t_day"], s2["cases"], s2["mean%"], s2["t_day"]))
    out["regime x fall size, h1 and h2 (grid), day-t"] = pd.DataFrame(res, columns=["reg", "z", "n1", "ex1%", "t1", "n2", "ex2%", "t2"]).round(3)

    fa = df[(df.reg == "falling agitated")].dropna(subset=["z", "ex1"])
    dn = fa[fa.z < 0]
    s = stats.linregress(-dn.z, dn.ex1)
    out["FA down days: slope ex1% on fall size (-z)"] = f"n {len(dn)} slope {s.slope*100:.3f}% t {s.slope/s.stderr:.2f}"
    # close location on down days
    dn = dn.copy()
    dn["locb"] = pd.cut(dn["loc"], [0, 0.33, 0.67, 1.0001], include_lowest=True)
    out["FA down days by close location"] = dn.groupby("locb", observed=True).apply(lambda g: daytt(g, "ex1")).round(3)
    # position days vs non-position days in FA
    fa = fa.copy()
    fa["inpos"] = fa.pos > 0
    out["FA in position vs not, h1"] = fa.groupby("inpos").apply(lambda g: daytt(g, "ex1")).round(3)
    fa["state"] = np.where(fa.z < -1, "bigfall", np.where(fa.z < 0, "smallfall", "up"))
    out["FA position share by state"] = fa.groupby("state").agg(n=("pos", "size"), share_pos=("inpos", "mean"),
                                                               mean_pos=("pos", "mean"), mean_fc=("fc", "mean")).round(3)
    out["FA corr forecast vs -z on down days"] = float(np.corrcoef(fa[fa.z < 0].fc, -fa[fa.z < 0].z)[0, 1])
    # big fall FA by coin with day-t
    out["FA z<-1 by coin h1"] = fa[fa.z < -1].groupby("coin").apply(lambda g: daytt(g, "ex1")).round(3)
    out["FA z<-1.5 h1"] = daytt(fa[fa.z < -1.5], "ex1").round(3)
    out["FA z<-1 by year h1"] = fa[fa.z < -1].groupby("year").apply(lambda g: daytt(g, "ex1")).round(3)
    return out
