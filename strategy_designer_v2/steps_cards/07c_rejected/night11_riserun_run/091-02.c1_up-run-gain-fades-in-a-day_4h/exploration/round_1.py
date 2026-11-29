import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            up = (r1 > 0)
            grp = (~up).cumsum()
            runlen = up.groupby(grp).cumsum().where(up, 0)
            start_close = c.shift(1)
            # close before the run started
            base = pd.Series(np.where(up & (runlen == 1), c.shift(1), np.nan)).ffill()
            gain = (c / base - 1).where(up, 0)
            usual = r1.abs().rolling(180, min_periods=45).mean()
            gain_u = gain / usual
            trend = c / c.shift(360) - 1
            prof = np.where(trend < -0.10, "falling", np.where(trend > 0.10, "rising", "choppy"))
            prof = pd.Series(prof).where(trend.notna(), None)
            # run just ended: this bar down, previous bar up
            prev_len = runlen.shift(1).fillna(0)
            prev_gain_u = gain_u.shift(1)
            ended = (~up) & (prev_len > 0)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in [1, 3, 6, 12, 18]:
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(len(c)) % h == 0)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd, "grid": grid,
                                  "runlen": runlen, "gain_u": gain_u, "prof": prof,
                                  "ended": ended, "prev_len": prev_len, "prev_gain_u": prev_gain_u,
                                  "day": day, "up": up})
                rows.append(d[d.grid & d.fwd.notna()])
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby(["coin", "h"]).fwd.mean().rename("drift")
    D = D.join(drift, on=["coin", "h"])
    D["ex"] = D.fwd - D.drift

    def tday(s):
        g = s.groupby(D.loc[s.index, "day"]).sum()
        n = len(s)
        m = s.mean()
        se = np.sqrt((g - g.mean() * 0 - 0).pow(2).sum() - 0) / n if n > 1 else np.nan
        # day-clustered: deviations summed per day
        dev = (s - m).groupby(D.loc[s.index, "day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": m / se if se > 0 else np.nan})

    out = {}
    # 1. during-run cases by profile and horizon: excess (long view; short wins if negative)
    sub = D[D.up & D.prof.notna()]
    out["during_run_by_prof_h"] = sub.groupby(["prof", "h"]).ex.apply(tday).unstack()
    # 2. falling, during run, by run-length bucket, h=6 and 18
    f = D[D.up & (D.prof == "falling")].copy()
    f["lenb"] = pd.cut(f.runlen, [0, 1, 2, 3, 5, 100], labels=["1", "2", "3", "4-5", "6+"])
    out["falling_run_len_h6_h18"] = f[f.h.isin([6, 18])].groupby(["h", "lenb"]).ex.apply(tday).unstack()
    f["gq"] = f.groupby("h").gain_u.transform(lambda x: pd.qcut(x.rank(method="first"), 5, labels=False))
    out["falling_gain_quint_by_h"] = f.groupby(["h", "gq"]).ex.apply(tday).unstack()
    # 3. run ended (first down bar), falling, by previous run length
    e = D[D.ended & (D.prof == "falling")].copy()
    e["lenb"] = pd.cut(e.prev_len, [0, 1, 2, 3, 5, 100], labels=["1", "2", "3", "4-5", "6+"])
    out["falling_after_run_end"] = e[e.h.isin([3, 6, 18])].groupby(["h", "lenb"]).ex.apply(tday).unstack()
    # 4. by coin, falling during-run top gain quintile, h=6
    top = f[(f.h == 6) & (f.gq == 4)]
    out["falling_topgain_h6_by_coin"] = top.groupby("coin").ex.apply(tday).unstack()
    return out
