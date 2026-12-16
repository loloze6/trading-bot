import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [2, 5, 10, 20, 40]
    # coin drift per horizon: non-overlapping grid over all windows
    drift, usual = {}, {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            lo = b["low"].values; cl = b["close"].values; hi = b["high"].values
            n = len(b)
            prior_low = pd.Series(lo).shift(1).rolling(20).min().values
            prior_high = pd.Series(hi).shift(1).rolling(20).max().values
            brk = cl < prior_low
            rc = (b["regime_trend"] == "rising").values & (b["regime_agitation"] == "calm").values
            last_brk = -999
            year = pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(n):
                if np.isnan(prior_low[i]):
                    continue
                age = i - last_brk if last_brk > -999 else np.nan
                if brk[i]:
                    last_brk_prev = last_brk
                    last_brk = i
                if not rc[i]:
                    continue
                rec = dict(coin=c, win=w, i=i, year=year[i], brk=bool(brk[i]),
                           age=(i - last_brk_prev) if (brk[i] and last_brk_prev > -999) else np.nan,
                           depth=cl[i] / prior_low[i] - 1, offhigh=cl[i] / prior_high[i] - 1,
                           day=str(b["timestamp"].iloc[i])[:10])
                for h in H:
                    if i + h < n:
                        r = cl[i + h] / cl[i] - 1
                        rec[f"u{h}"] = -(r - drift[(c, h)])
                        rec[f"t{h}"] = -r
                        rec[f"s{h}"] = rec[f"u{h}"] / usual[(c, h)]
                    else:
                        rec[f"u{h}"] = np.nan
                # recovered above broken low within 10 bars
                if brk[i] and i + 10 < n:
                    rec["recov10"] = float((cl[i+1:i+11] > prior_low[i]).any())
                rows.append(rec)
    df = pd.DataFrame(rows)

    def tday(s, days):
        g = pd.DataFrame({"v": s.values, "d": days.values}).dropna()
        if len(g) < 3: return np.nan, len(g), 0
        m = g["v"].mean()
        dev = (g["v"] - m).groupby(g["d"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return m / se if se > 0 else np.nan, len(g), g["d"].nunique()

    def grid(sub, h):
        sub = sub.copy(); sub["cell"] = sub["i"] // h
        return sub.sort_values("i").groupby(["coin", "win", "cell"]).head(1)

    out = {}
    B = df[df.brk]
    NB = df[~df.brk]
    hz = []
    for h in H:
        g = grid(B, h).dropna(subset=[f"u{h}"])
        t, n, d = tday(g[f"u{h}"], g["day"])
        gn = grid(NB, h).dropna(subset=[f"u{h}"])
        tn, nn, dn = tday(gn[f"u{h}"], gn["day"])
        hz.append(dict(h=h, brk_unusual_short=g[f"u{h}"].mean(), brk_total_short=g[f"t{h}"].mean(),
                       brk_strength=g[f"s{h}"].mean(), t=t, n=n, days=d,
                       other_unusual_short=gn[f"u{h}"].mean(), other_t=tn, other_n=nn,
                       share_pos=(g[f"u{h}"] > 0).mean(), median=g[f"u{h}"].median()))
    out["by_horizon"] = pd.DataFrame(hz)
    g20 = grid(B, 20).dropna(subset=["u20"])
    out["by_coin_h20"] = g20.groupby("coin")["u20"].agg(["mean", "median", "count"])
    out["by_year_h20"] = g20.groupby("year")["u20"].agg(["mean", "median", "count"])
    g20 = g20.copy()
    g20["age_q"] = pd.qcut(g20["age"].rank(method="first"), 3, labels=["short", "mid", "long"])
    g20["depth_q"] = pd.qcut(g20["depth"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
    g20["offhigh_q"] = pd.qcut(g20["offhigh"].rank(method="first"), 3, labels=["far", "mid", "near"])
    out["by_age_h20"] = g20.groupby("age_q")[["u20", "age"]].agg(["mean", "count"])
    out["by_depth_h20"] = g20.groupby("depth_q")[["u20", "depth"]].agg(["mean", "count"])
    out["by_offhigh_h20"] = g20.groupby("offhigh_q")[["u20", "offhigh"]].agg(["mean", "count"])
    g10 = grid(B, 10).dropna(subset=["u10"]).copy()
    g10["age_q"] = pd.qcut(g10["age"].rank(method="first"), 3, labels=["short", "mid", "long"])
    out["by_age_h10"] = g10.groupby("age_q")["u10"].agg(["mean", "count"])
    out["corr_age_u20_spearman"] = float(stats.spearmanr(g20["age"], g20["u20"], nan_policy="omit")[0])
    out["corr_depth_u20_spearman"] = float(stats.spearmanr(g20["depth"], g20["u20"], nan_policy="omit")[0])
    out["recov10_share"] = float(B["recov10"].mean())
    out["top5_share_of_sum_u20"] = float(g20["u20"].nlargest(5).sum() / g20["u20"].sum())
    out["n_rc_days"] = int(len(df)); out["n_break_days"] = int(len(B))
    return out
