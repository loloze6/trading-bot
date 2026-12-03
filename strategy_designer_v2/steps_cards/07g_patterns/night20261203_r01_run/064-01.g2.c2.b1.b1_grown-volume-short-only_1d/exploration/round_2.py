import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); n = len(b)
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            run = np.zeros(n); k = 0; cens = np.zeros(n, bool); startcens = False
            for i in range(n):
                if ra[i]:
                    if k == 0: startcens = (i == 0)
                    k += 1
                else:
                    k = 0; startcens = False
                run[i] = k; cens[i] = startcens
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n), "ra": ra, "run": run, "cens": cens,
                              "r5": c.pct_change(5), "r10": c.pct_change(10),
                              "dhigh20": c / b["high"].rolling(20).max() - 1,
                              "vol20": c.pct_change().rolling(20).std(),
                              "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            for h in (5, 10, 20):
                f[f"fw{h}"] = c.shift(-h) / c - 1
                f[f"g{h}"] = (np.arange(n) % h) == 0
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    for h in (5, 10, 20):
        g = df[df[f"g{h}"]].dropna(subset=[f"fw{h}"])
        drift = g.groupby("coin")[f"fw{h}"].mean()
        df[f"ex{h}"] = df[f"fw{h}"] - df["coin"].map(drift)
    out = {}
    ra = df[df.ra]
    # run quintile-ish buckets, uncensored only
    bins = [0, 20, 40, 80, 160, 10000]
    res = []
    for cen in (False, True):
        s0 = ra if cen else ra[~ra.cens]
        for h in (5, 10, 20):
            s = s0[s0[f"g{h}"]].dropna(subset=[f"ex{h}"])
            s = s.assign(b=pd.cut(s.run, bins))
            for bk, gg in s.groupby("b", observed=True):
                res.append({"incl_cens": cen, "h": h, "bucket": str(bk), "n": len(gg),
                            "fw": gg[f"fw{h}"].mean(), "ex": gg[f"ex{h}"].mean(),
                            "t_ex": gg[f"ex{h}"].mean() / (gg[f"ex{h}"].std() / np.sqrt(len(gg))) if len(gg) > 2 else np.nan})
    out["run_buckets"] = pd.DataFrame(res).round(4)
    # uncensored spearman of log(run) per coin, h=10
    s = ra[(~ra.cens) & ra.g10].dropna(subset=["ex10"])
    pc = []
    for coin, gg in s.groupby("coin"):
        if len(gg) > 5:
            pc.append({"coin": coin, "n": len(gg), "rho": stats.spearmanr(gg.run, gg.ex10).correlation,
                       "early_ex": gg.loc[gg.run <= 40, "ex10"].mean(), "late_ex": gg.loc[gg.run > 40, "ex10"].mean()})
    out["run_by_coin_h10"] = pd.DataFrame(pc).round(4)
    # by window: early vs late
    s = s.assign(early=s.run <= 40)
    out["run_by_win_h10"] = s.groupby(["win", "early"])["ex10"].agg(["count", "mean"]).round(4)
    # day-summed t for early (run<=40) h=10 and h=20
    tt = []
    for h in (5, 10, 20):
        ss = ra[(~ra.cens) & ra[f"g{h}"] & (ra.run <= 40)].dropna(subset=[f"ex{h}"])
        # day key: coin-independent via pos is not date; use per-window pos + win as proxy for day
        dk = ss.groupby(["win", "pos"])[f"ex{h}"].sum()
        tt.append({"h": h, "n_cases": len(ss), "n_days": len(dk), "mean": ss[f"ex{h}"].mean(),
                   "t_day": dk.mean() / (dk.std() / np.sqrt(len(dk))) * 1.0,
                   "fw_mean": ss[f"fw{h}"].mean(), "share_down": (ss[f"fw{h}"] < 0).mean()})
    out["early_t"] = pd.DataFrame(tt).round(4)
    # what came before an RA period start: is the early phase after trend just confirmed? compare: dhigh20 tercile within early
    e = ra[(~ra.cens) & ra.g10 & (ra.run <= 40)].dropna(subset=["ex10", "dhigh20"])
    out["early_dhigh_terc"] = e.groupby(pd.qcut(e.dhigh20, 3, labels=["far", "mid", "near"]))["ex10"].agg(["count", "mean"]).round(4)
    # rising calm control: run length effect same?
    rows2 = []
    for (tr, ag), gg in df[df.g10].dropna(subset=["ex10"]).groupby(["trend", "agit"]):
        if tr == "unknown" or ag == "unknown": continue
        rows2.append({"reg": f"{tr} {ag}", "n": len(gg), "ex10": gg.ex10.mean()})
    out["regime_ex10"] = pd.DataFrame(rows2).round(4)
    # book: largest daily losses/gains context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd, ignore_index=True).dropna(subset=["book_return"])
    D = D[D.book_return != 0]
    out["book_days_nonzero"] = len(D)
    out["book_ret_by_coin"] = D.groupby("coin")["book_return"].agg(["count", "mean", "sum"]).round(5)
    return out
