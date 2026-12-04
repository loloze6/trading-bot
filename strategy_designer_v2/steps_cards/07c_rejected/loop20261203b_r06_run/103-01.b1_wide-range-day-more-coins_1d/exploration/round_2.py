import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    H = [3, 5, 7, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 30:
                continue
            hl = (b["high"] - b["low"])
            ratio = hl / hl.rolling(20).mean() - 1
            ret1 = b["close"] / b["close"].shift(1) - 1
            clv = (b["close"] - b["low"]) / hl.replace(0, np.nan)
            sd20 = ret1.rolling(20).std()
            for h in H:
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, len(b), h):
                    if i + h >= len(b):
                        continue
                    rows.append(dict(coin=coin, win=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(), h=h,
                                     fwd=fwd.iloc[i], ratio=ratio.iloc[i], ret1=ret1.iloc[i], clv=clv.iloc[i],
                                     z1=ret1.iloc[i] / sd20.iloc[i] if sd20.iloc[i] > 0 else np.nan,
                                     reg=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "agitated")))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    r = df[df.reg].dropna(subset=["ratio", "ret1", "clv", "z1"]).copy()
    r["wp"] = r.ratio.clip(lower=0)
    r["w_up"] = r.wp * (r.ret1 > 0)
    r["w_dn"] = r.wp * (r.ret1 <= 0)
    r["w_loc"] = r.wp * (2 * r.clv - 1)
    r["w_dir"] = r.wp * np.sign(r.ret1)
    out = {}
    res = {}
    for h in H:
        g = r[r.h == h]
        for x in ["wp", "w_up", "w_dn", "w_loc", "w_dir", "z1", "clv"]:
            s = stats.linregress(g[x], g.ex)
            # day-clustered t of mean ex weighted by signal sign subset
            res[(h, x)] = {"slope": s.slope, "t": s.slope / s.stderr, "n": len(g)}
    out["slopes"] = pd.DataFrame(res).T
    # graded within wide up days: ratio terciles, h5 and h10
    def summ(g):
        d = g.groupby("day").ex.sum()
        return pd.Series({"n": len(g), "days": len(d), "mean_ex%": 100 * g.ex.mean(), "mean_fwd%": 100 * g.fwd.mean(),
                          "t_day": d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) * 1 if len(d) > 2 else np.nan})
    r["cls"] = np.where(r.wp == 0, "notwide", np.where(r.clv > 0.5, "wide_highclose", "wide_lowclose"))
    out["h_by_class"] = r.groupby(["h", "cls"]).apply(summ)
    wu = r[(r.wp > 0) & (r.ret1 > 0)].copy()
    wu["wt"] = wu.groupby("h")["wp"].transform(lambda s: pd.qcut(s, 2, labels=False, duplicates="drop"))
    out["wide_up_by_width_half"] = wu.groupby(["h", "wt"]).apply(summ)
    # w_loc by coin and year at h5 and h10
    rr = {}
    for (h, c), g in r[r.h.isin([5, 10])].groupby(["h", "coin"]):
        if len(g) > 8:
            s = stats.linregress(g.w_loc, g.ex)
            rr[(h, c)] = {"slope": s.slope, "t": s.slope / s.stderr, "n": len(g)}
    out["w_loc_by_coin"] = pd.DataFrame(rr).T
    ry = {}
    for (h, y), g in r[r.h.isin([5, 10])].groupby(["h", "year"]):
        if len(g) > 8:
            s = stats.linregress(g.w_loc, g.ex)
            ry[(h, y)] = {"slope": s.slope, "t": s.slope / s.stderr, "n": len(g)}
    out["w_loc_by_year"] = pd.DataFrame(ry).T
    return out
