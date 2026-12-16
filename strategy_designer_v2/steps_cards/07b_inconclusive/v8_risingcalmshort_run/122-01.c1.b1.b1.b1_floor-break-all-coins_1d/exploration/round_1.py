def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3, 5, 10, 20]
    out = {}
    # drift and usual move per coin, per horizon
    drift = {}; usual = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs += list(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    base = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            lo = b["low"]
            prior = lo.rolling(20, min_periods=20).min().shift(1).values
            brk = cl < prior
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            year = pd.to_datetime(b["timestamp"]).dt.year.values
            last_brk = -10**9
            gaps = np.full(len(b), np.nan)
            depth = np.where(brk, cl / prior - 1, np.nan)
            for i in range(len(b)):
                if brk[i]:
                    gaps[i] = i - last_brk if last_brk > -10**8 else np.nan
                    last_brk = i
            for h in H:
                seen = set()
                for i in range(len(b) - h):
                    if not rc[i]:
                        continue
                    r = cl[i + h] / cl[i] - 1
                    un = -(r - drift[(c, h)])
                    cell = i // h
                    if brk[i] and cell not in seen:
                        seen.add(cell)
                        rows.append(dict(coin=c, win=w, h=h, year=year[i], gap=gaps[i], depth=depth[i],
                                         un=un, tot=-r, strength=un / usual[(c, h)], day=str(b["timestamp"].iloc[i])[:10],
                                         fc=b["forecast"].iloc[i]))
                    if (not brk[i]) and i % h == 0:
                        base.append(dict(coin=c, h=h, un=un))
    df = pd.DataFrame(rows); bs = pd.DataFrame(base)
    def summ(g):
        d = g.groupby("day")["un"].sum()
        m = g["un"].mean(); n = len(g)
        se = d.std(ddof=1) * np.sqrt(len(d)) / n if len(d) > 1 else np.nan
        return pd.Series(dict(n=n, days=len(d), mean_un=m, t_day=m / se if se else np.nan,
                              mean_tot=g["tot"].mean(), strength=g["strength"].mean(),
                              share_fall=(g["tot"] > 0).mean(), median_un=g["un"].median()))
    out["by_horizon"] = df.groupby("h").apply(summ)
    out["base_nonbreak_by_h"] = bs.groupby("h")["un"].agg(["count", "mean"])
    d20 = df[df.h == 20].copy()
    out["h20_by_coin"] = d20.groupby("coin").apply(summ)
    out["h20_by_year"] = d20.groupby("year").apply(summ)
    d10 = df[df.h == 10].copy()
    out["h10_by_coin"] = d10.groupby("coin").apply(summ)
    for nm, dd in [("h20", d20), ("h10", d10)]:
        dd = dd.copy()
        dd["gapq"] = pd.qcut(dd["gap"].rank(method="first"), 3, labels=["recent", "mid", "long"]) if dd["gap"].notna().sum() > 6 else np.nan
        out[nm + "_by_gap_tercile"] = dd.groupby("gapq").apply(summ)
        out[nm + "_gap_missing"] = int(dd["gap"].isna().sum())
        out[nm + "_spearman_gap_un"] = str(stats.spearmanr(dd["gap"], dd["un"], nan_policy="omit"))
        dd["depq"] = pd.qcut(dd["depth"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
        out[nm + "_by_depth_tercile"] = dd.groupby("depq").apply(summ)
    out["top5_share_h20"] = float(d20["un"].nlargest(5).sum() / d20["un"].sum())
    out["fc_desc_h20"] = d20["fc"].describe()
    return out
