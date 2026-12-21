def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            fall = z.shift(2)
            slide = (c / c.shift(2) - 1) / sd.shift(2)
            n = len(b)
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "h": h, "fall": fall, "slide": slide,
                                   "fwd": fwd, "grid": np.arange(n) % h == 0,
                                   "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                                   "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
                rows.append(df)
    d = pd.concat(rows)
    d = d[d.fwd.notna() & d.fall.notna() & d.slide.notna()]
    drift = d[d.grid].groupby(["coin", "h"]).fwd.mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d.fwd - d.drift
    d["cell"] = d.pos // d.h
    fc = d[d.reg == "falling calm"]
    out = {}
    res = []
    for thr in (-1.0, -1.5, -2.0):
        for h in (5, 10, 20):
            x = fc[(fc.h == h)]
            sf = x[(x.fall <= thr) & (x.slide <= 0)].sort_values("pos").groupby(["coin", "w", "cell"]).first()
            sr = x[(x.fall <= thr) & (x.slide > 0)].sort_values("pos").groupby(["coin", "w", "cell"]).first()
            # cluster by day
            dsum = sf.groupby("day").ex.sum()
            tday = dsum.mean() / (dsum.std(ddof=1) / np.sqrt(len(dsum))) if len(dsum) > 2 else np.nan
            welch = stats.ttest_ind(sf.ex, sr.ex, equal_var=False).statistic if len(sf) > 2 and len(sr) > 2 else np.nan
            sp_fall = stats.spearmanr(sf.fall, sf.ex).correlation if len(sf) > 3 else np.nan
            sl = stats.linregress(-sf.fall, sf.ex) if len(sf) > 3 else None
            sev = -(sf.fall) + (-sf.slide).clip(lower=0)
            sp_sev = stats.spearmanr(sev, sf.ex).correlation if len(sf) > 3 else np.nan
            res.append({"thr": thr, "h": h, "n_failed": len(sf), "days": len(dsum), "mean_ex_failed": sf.ex.mean(),
                        "t_day": tday, "n_reb": len(sr), "mean_ex_reb": sr.ex.mean(), "welch_failed_minus_reb": welch,
                        "spear_fall_ex": sp_fall, "slope_ex_per_sigma": sl.slope if sl else np.nan,
                        "t_slope": sl.slope / sl.stderr if sl else np.nan, "spear_severity_ex": sp_sev,
                        "n_coins": sf.reset_index().coin.nunique()})
    out["falling_calm_thresholds"] = pd.DataFrame(res)
    # calm any trend, threshold -1.5, h 10 and 20
    res2 = []
    for reg in ["falling calm", "choppy calm", "rising calm", "falling agitated", "rising agitated", "choppy agitated"]:
        for h in (10, 20):
            x = d[(d.reg == reg) & (d.h == h)]
            sf = x[(x.fall <= -1.5) & (x.slide <= 0)].sort_values("pos").groupby(["coin", "w", "cell"]).first()
            if len(sf) < 3:
                continue
            dsum = sf.groupby("day").ex.sum()
            res2.append({"reg": reg, "h": h, "n": len(sf), "mean_ex": sf.ex.mean(),
                         "t_day": dsum.mean() / (dsum.std(ddof=1) / np.sqrt(len(dsum))) if len(dsum) > 2 else np.nan,
                         "spear_fall_ex": stats.spearmanr(sf.fall, sf.ex).correlation})
    out["by_regime_thr1.5"] = pd.DataFrame(res2)
    x = fc[(fc.h == 10)]
    sf = x[(x.fall <= -1.5) & (x.slide <= 0)].sort_values("pos").groupby(["coin", "w", "cell"]).first().reset_index()
    out["fc_thr1.5_h10_by_coin"] = sf.groupby("coin").ex.agg(["count", "mean"])
    sf["year"] = sf.day.dt.year
    out["fc_thr1.5_h10_by_year"] = sf.groupby("year").ex.agg(["count", "mean"])
    return out
