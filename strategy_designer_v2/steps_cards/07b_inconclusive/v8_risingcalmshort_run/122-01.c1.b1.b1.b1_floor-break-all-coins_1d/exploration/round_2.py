def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [10, 20]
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
    # forecast and component values on active bars
    fcs = []; ages = []
    for c, ws in bars.items():
        for w, b in ws.items():
            a = b[b["forecast"] != 0]
            fcs += list(a["forecast"].round(2))
            col = "debug_info.components.break_age.last_history_value"
            if col in b.columns:
                ages += list(b.loc[b["forecast"] != 0, col].dropna())
    out["active_forecast_counts"] = pd.Series(fcs).value_counts().head(15) if fcs else "none"
    out["break_age_raw_desc"] = pd.Series(ages, dtype=float).describe() if ages else "not recorded"
    # alternative floor lengths, every regime bar counted on grid, rising calm
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            for L in [10, 20, 40]:
                prior = b["low"].rolling(L, min_periods=L).min().shift(1).values
                brk = cl < prior
                last = None
                for h in H:
                    seen = set()
                    for i in range(len(b) - h):
                        if not (rc[i] and brk[i]):
                            continue
                        cell = i // h
                        if cell in seen:
                            continue
                        seen.add(cell)
                        r = cl[i + h] / cl[i] - 1
                        rows.append(dict(L=L, h=h, coin=c, un=-(r - drift[(c, h)]), tot=-r,
                                         depth=cl[i] / prior[i] - 1, day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    def summ(g):
        d = g.groupby("day")["un"].sum()
        m = g["un"].mean(); n = len(g)
        se = d.std(ddof=1) * np.sqrt(len(d)) / n if len(d) > 1 else np.nan
        rho = stats.spearmanr(g["depth"], g["un"]).statistic if n > 3 else np.nan
        return pd.Series(dict(n=n, days=len(d), mean_un=m, t_day=m / se if se else np.nan,
                              mean_tot=g["tot"].mean(), share_fall=(g["tot"] > 0).mean(),
                              spearman_depth_vs_un=rho))
    out["by_floor_len_h"] = df.groupby(["L", "h"]).apply(summ)
    return out
