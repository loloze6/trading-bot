def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 15]
    drift, usual = {}, {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
    # event study: down days in rising calm / rising agitated, events kept non-overlapping (gap >= 10 bars) per coin-window
    ev = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            r1 = pd.Series(cl).pct_change()
            dsc = (r1 / r1.abs().rolling(90, min_periods=60).mean()).values
            r10 = pd.Series(cl).pct_change(10)
            sc10 = (r10 / r10.abs().rolling(90, min_periods=60).mean()).values
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clpos = ((b["close"] - b["low"]) / rng).values
            tr = b["regime_trend"].values; ag = b["regime_agitation"].values
            n = len(b); last = -999
            for i in range(n):
                if not (dsc[i] <= -1.0): continue
                if tr[i] != "rising" or ag[i] not in ("calm", "agitated"): continue
                if i - last < 10: continue
                last = i
                rec = dict(coin=c, win=w, reg=ag[i], dsc=dsc[i], clpos=clpos[i], sc10=sc10[i],
                           year=pd.Timestamp(b["timestamp"].iloc[i]).year, day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()))
                for h in H:
                    rec[f"u{h}"] = (cl[i + h] / cl[i] - 1 - drift[(c, h)]) if i + h < n else np.nan
                # delayed: from day 3 to day 10 / 15
                for a, z in [(3, 10), (3, 15), (5, 15)]:
                    rec[f"d{a}_{z}"] = (cl[i + z] / cl[i + a] - 1 - drift[(c, z)] * (z - a) / z) if i + z < n else np.nan
                ev.append(rec)
    e = pd.DataFrame(ev)
    def summ(s, col):
        x = s[col].dropna()
        if len(x) < 3: return pd.Series({"n": len(x), "mean": np.nan, "t": np.nan})
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))})
    cols = [f"u{h}" for h in H] + ["d3_10", "d3_15", "d5_15"]
    out = {}
    tab = []
    for reg in ["calm", "agitated"]:
        for col in cols:
            r = summ(e[e.reg == reg], col); r["reg"] = reg; r["col"] = col; tab.append(r)
    out["events_down_day_rising_by_agitation_long_unusual"] = pd.DataFrame(tab)
    c = e[e.reg == "calm"].copy()
    c["dbin"] = pd.cut(c["dsc"], [-99, -2, -1.5, -1])
    tab = []
    for col in ["u1", "u3", "u10", "u15", "d3_15"]:
        g = c.groupby("dbin", observed=True).apply(lambda s: summ(s, col)); g["col"] = col; tab.append(g.reset_index())
    out["calm_by_width"] = pd.concat(tab)
    c["lowclose"] = c["clpos"] <= 0.3
    tab = []
    for col in ["u1", "u3", "u10", "u15", "d3_15"]:
        g = c.groupby("lowclose").apply(lambda s: summ(s, col)); g["col"] = col; tab.append(g.reset_index())
    out["calm_by_lowclose"] = pd.concat(tab)
    sp = {}
    for col in ["u1", "u3", "u10", "u15", "d3_15"]:
        s = c[["dsc", col]].dropna(); r, p = stats.spearmanr(s["dsc"], s[col]); sp[col] = (len(s), r, p)
    out["calm_spearman_width_vs_long_unusual"] = pd.DataFrame(sp, index=["n", "rho", "p"]).T
    tab = []
    for col in ["u3", "u15"]:
        g = c.groupby("coin").apply(lambda s: summ(s, col)); g["col"] = col; tab.append(g.reset_index())
    out["calm_by_coin"] = pd.concat(tab)
    tab = []
    for col in ["u3", "u15"]:
        g = c.groupby("year").apply(lambda s: summ(s, col)); g["col"] = col; tab.append(g.reset_index())
    out["calm_by_year"] = pd.concat(tab)
    out["calm_events_distinct_days"] = int(c["day"].nunique())
    return out
