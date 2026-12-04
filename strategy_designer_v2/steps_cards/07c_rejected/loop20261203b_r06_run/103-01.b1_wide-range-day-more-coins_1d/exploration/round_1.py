import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 30:
                continue
            rng = (b["high"] - b["low"]) / b["close"].shift(1)
            ratio = (b["high"] - b["low"]) / (b["high"] - b["low"]).rolling(20).mean() - 1
            ret1 = b["close"] / b["close"].shift(1) - 1
            clv = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            ret20 = b["close"] / b["close"].shift(20) - 1
            for h in H:
                fwd = b["close"].shift(-h) / b["close"] - 1
                idx = np.arange(0, len(b), h)
                for i in idx:
                    if i + h >= len(b):
                        continue
                    rows.append(dict(coin=coin, win=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year, h=h,
                                     fwd=fwd.iloc[i], ratio=ratio.iloc[i], ret1=ret1.iloc[i], clv=clv.iloc[i],
                                     ret20=ret20.iloc[i],
                                     reg=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "agitated"),
                                     fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    # drift per coin per h over all windows
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    r = df[df.reg & df.ratio.notna()].copy()
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex%": 100 * g.ex.mean(), "mean_fwd%": 100 * g.fwd.mean(),
                          "t": g.ex.mean() / (g.ex.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan})
    r["rq"] = r.groupby("h")["ratio"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["regime_by_h_ratio_quintile"] = r.groupby(["h", "rq"]).apply(summ)
    out["regime_ratio_quintile_bounds_h5"] = r[r.h == 5].groupby("rq")["ratio"].agg(["min", "max"])
    r["dir"] = np.where(r.ret1 > 0, "up", "down")
    r["wide"] = np.where(r.ratio > 0, "wide", "narrow")
    out["regime_by_h_wide_dir"] = r.groupby(["h", "wide", "dir"]).apply(summ)
    r["clvb"] = pd.cut(r.clv, [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["regime_h5_wide_clv"] = r[r.h == 5].groupby(["wide", "clvb"]).apply(summ)
    out["regime_h5_by_coin_wide"] = r[r.h == 5].groupby(["coin", "wide"]).apply(summ)
    out["regime_h5_by_year_wide"] = r[r.h == 5].groupby(["year", "wide"]).apply(summ)
    # correlation of ex with ratio per h
    cr = {}
    for h in H:
        g = r[r.h == h]
        s = stats.linregress(g.ratio, g.ex)
        cr[h] = {"slope": s.slope, "t": s.slope / s.stderr, "n": len(g)}
    out["slope_ex_on_ratio_by_h"] = pd.DataFrame(cr).T
    # signed: ex on ratio*sign(ret1)
    cs = {}
    for h in H:
        g = r[r.h == h].dropna(subset=["ret1"])
        x = g.ratio.clip(lower=0) * np.sign(g.ret1)
        s = stats.linregress(x, g.ex)
        cs[h] = {"slope": s.slope, "t": s.slope / s.stderr, "n": len(g)}
    out["slope_ex_on_wide_x_dir_by_h"] = pd.DataFrame(cs).T
    # outside regime for comparison, h5
    o = df[(~df.reg) & df.ratio.notna() & (df.h == 5)].copy()
    o["wide"] = np.where(o.ratio > 0, "wide", "narrow")
    o["dir"] = np.where(o.ret1 > 0, "up", "down")
    out["outside_h5_wide_dir"] = o.groupby(["wide", "dir"]).apply(summ)
    return out
