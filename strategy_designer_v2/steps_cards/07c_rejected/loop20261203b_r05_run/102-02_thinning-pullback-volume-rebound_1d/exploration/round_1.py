def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in [1, 3, 5, 10]:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float)
            lv = np.log(np.where(v > 0, v, np.nan))
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                if i < 20: continue
                win = c[i-9:i+1]
                hi_pos = i - 9 + int(np.argmax(win))
                hi = win.max()
                depth = c[i] / hi - 1
                k = i - hi_pos
                slope = np.nan
                if k >= 2:
                    y = lv[hi_pos:i+1]; x = np.arange(len(y))
                    m = ~np.isnan(y)
                    if m.sum() >= 3: slope = -np.polyfit(x[m], y[m], 1)[0]
                pull_vol = np.nanmean(v[hi_pos+1:i+1]) if k >= 1 else np.nan
                adv_vol = np.nanmean(v[max(0, hi_pos-9):hi_pos+1])
                ratio = np.log(pull_vol / adv_vol) if k >= 1 else np.nan
                ret10 = c[hi_pos] / c[max(0, hi_pos-10)] - 1
                d = dict(coin=coin, w=w, pos=i, rt=b["regime_trend"].iat[i], ra=b["regime_agitation"].iat[i],
                         depth=depth, k=k, fade=slope, ratio=ratio, adv=ret10, year=ts.iat[i].year,
                         day=ts.iat[i].floor("D"),
                         fc=b.get("debug_info.components.vol_fade.post_pipeline_value", pd.Series(np.nan, index=b.index)).iat[i])
                for h in [1, 3, 5, 10]:
                    d[f"ex{h}"] = (c[i+h] / c[i] - 1 - drift[(coin, h)]) if (i + h < n and i % h == 0) else np.nan
                    d[f"tot{h}"] = (c[i+h] / c[i] - 1) if (i + h < n and i % h == 0) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    rc = df[(df.rt == "rising") & (df.ra == "calm")]
    pb = rc[rc.depth < 0]
    out = {}
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100*x.mean(), "t": x.mean()/x.std(ddof=1)*np.sqrt(len(x)) if len(x) > 2 else np.nan})
    out["rc_all_vs_pullback_vs_athigh"] = pd.DataFrame({
        f"{lab}_h{h}": summ(g, f"ex{h}") for lab, g in [("pb", pb), ("athigh", rc[rc.depth >= 0])] for h in [1, 3, 5, 10]}).T
    for var in ["fade", "ratio", "depth"]:
        p5 = pb[pb.ex5.notna() & pb[var].notna()].copy()
        p5["q"] = pd.qcut(p5[var], 5, labels=False, duplicates="drop")
        out[f"pb_{var}_quintile_ex5"] = p5.groupby("q").apply(lambda g: pd.Series({"lo": g[var].min(), "hi": g[var].max(), **summ(g, "ex5").to_dict()}))
        p10 = pb[pb.ex10.notna() & pb[var].notna()].copy()
        p10["q"] = pd.qcut(p10[var], 5, labels=False, duplicates="drop")
        out[f"pb_{var}_quintile_ex10"] = p10.groupby("q").apply(lambda g: summ(g, "ex10"))
    # correlations by horizon
    cr = {}
    for var in ["fade", "ratio", "depth", "k", "adv"]:
        for h in [1, 3, 5, 10]:
            s = pb[[var, f"ex{h}"]].dropna()
            r, p = stats.pearsonr(s[var], s[f"ex{h}"]) if len(s) > 10 else (np.nan, np.nan)
            cr[(var, h)] = {"n": len(s), "r": r, "t": r*np.sqrt((len(s)-2)/(1-r*r)) if len(s) > 10 else np.nan}
    out["corr_pullback"] = pd.DataFrame(cr).T
    out["pb_by_coin_ex5"] = pb.groupby("coin").apply(lambda g: summ(g, "ex5"))
    out["pb_by_year_ex5"] = pb.groupby("year").apply(lambda g: summ(g, "ex5"))
    # interaction: deep vs shallow x fade sign
    p5 = pb[pb.ex5.notna() & pb.ratio.notna()].copy()
    p5["deep"] = p5.depth < p5.depth.median()
    p5["light"] = p5.ratio < p5.ratio.median()
    out["deep_x_light_ex5"] = p5.groupby(["deep", "light"]).apply(lambda g: summ(g, "ex5"))
    out["all_bars_by_regime_ex5"] = df.groupby(["rt", "ra"]).apply(lambda g: summ(g, "ex5"))
    return out
