def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [2, 5, 10, 20, 30]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    r.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(r) if r else np.nan
    rows = []
    base = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values; lo = b["low"].values
            n = len(b)
            prevmin = pd.Series(lo).shift(1).rolling(20).min().values
            brk = (cl < prevmin)
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            last = -999
            # drought: bars since previous break (within window)
            seen = set()
            for i in range(n):
                cell = i // 20
                d = i - last if last >= 0 else np.nan
                if brk[i]:
                    last_prev = last
                    last = i
                else:
                    last_prev = None
                if rc[i] and i + 20 < n:
                    rec = {"coin": c, "win": w, "cell": cell, "i": i, "brk": bool(brk[i]),
                           "drought": (i - last_prev) if (brk[i] and last_prev is not None and last_prev >= 0) else np.nan,
                           "depth": cl[i] / prevmin[i] - 1 if not np.isnan(prevmin[i]) else np.nan,
                           "fwd_rc": rc[min(i + 20, n - 1)],
                           "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                    for h in H:
                        if i + h < n:
                            rec[f"x{h}"] = -(cl[i + h] / cl[i] - 1 - drift[(c, h)])
                    rows.append(rec)
    df = pd.DataFrame(rows)
    br = df[df.brk].sort_values("i").groupby(["coin", "win", "cell"]).first().reset_index()
    nb = df[~df.brk].groupby(["coin", "win", "cell"]).first().reset_index()
    out = {}
    def summ(g):
        res = {}
        for h in H:
            x = g[f"x{h}"].dropna()
            res[f"mean{h}"] = x.mean(); res[f"t{h}"] = stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan
        res["n"] = len(g)
        return pd.Series(res)
    out["breaks_vs_other_rc_days"] = pd.DataFrame({"break": summ(br), "other_rc": summ(nb)})
    out["by_coin"] = br.groupby("coin").apply(summ)
    out["by_year"] = br.groupby("year").apply(summ)
    br["dq"] = pd.qcut(br["drought"].rank(method="first"), 3, labels=["short", "mid", "long"]) if br["drought"].notna().sum() > 5 else np.nan
    out["by_drought_tercile"] = br.groupby("dq").apply(summ)
    out["no_prior_break_in_window"] = summ(br[br.drought.isna()])
    br["deq"] = pd.qcut(br["depth"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
    out["by_depth_tercile"] = br.groupby("deq").apply(summ)
    out["spearman_drought_x20"] = br[["drought", "x20"]].dropna().corr(method="spearman").iloc[0, 1]
    out["spearman_depth_x20"] = br[["depth", "x20"]].dropna().corr(method="spearman").iloc[0, 1]
    out["share_x20_pos"] = (br["x20"] > 0).mean()
    out["x20_median"] = br["x20"].median()
    out["x20_without_top3"] = br["x20"].sort_values().iloc[:-3].mean()
    return out
