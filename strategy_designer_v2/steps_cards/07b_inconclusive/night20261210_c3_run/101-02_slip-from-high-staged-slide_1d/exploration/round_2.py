def explore(data):
    import numpy as np, pandas as pd, json, ast
    from scipy import stats
    def getpp(v):
        if isinstance(v, dict):
            d = v
        elif isinstance(v, str):
            try:
                d = json.loads(v)
            except Exception:
                try:
                    d = ast.literal_eval(v)
                except Exception:
                    return np.nan
        else:
            return np.nan
        try:
            return float(d["slip"]["post_pipeline_value"])
        except Exception:
            return np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            s = pd.Series(c)
            r = s.pct_change()
            hi = s.rolling(20, min_periods=20).max()
            vol = r.rolling(30, min_periods=20).std()
            slip = (s / hi - 1) / vol
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fc = b["forecast"].astype(float)
            n = len(b)
            for off in [0, 5, 10, 15]:
                for t in range(off, n, 20):
                    if t + 20 >= n:
                        break
                    if not rc.iloc[t]:
                        continue
                    pp = getpp(b["debug_info.components"].iloc[t]) if "debug_info.components" in b else np.nan
                    rows.append({"coin": coin, "win": w, "off": off, "slip": slip.iloc[t],
                                 "pp": pp, "fc": fc.iloc[t],
                                 "r5_20": c[t+20]/c[t+5]-1, "r0_20": c[t+20]/c[t]-1})
    df = pd.DataFrame(rows)
    out = {}
    out["pp_parsed_share"] = float(df["pp"].notna().mean()) if len(df) else np.nan
    def reg(d, x, y):
        d = d[[x, y]].dropna()
        if len(d) < 8 or d[x].std() == 0:
            return len(d), np.nan, np.nan
        res = stats.linregress(d[x], d[y])
        return len(d), res.slope, res.slope / res.stderr
    tab = []
    for off in [0, 5, 10, 15]:
        d = df[df.off == off]
        for x in ["slip", "pp", "fc"]:
            for y in ["r5_20", "r0_20"]:
                n, sl, t = reg(d, x, y)
                tab.append({"off": off, "x": x, "y": y, "n": n, "slope": sl, "t": t})
    out["by_grid_offset_and_regressor"] = pd.DataFrame(tab)
    d0 = df[df.off == 0]
    out["grid0_fc_zero_share"] = float((d0["fc"] == 0).mean())
    out["grid0_corr_slip_fc"] = float(d0[["slip", "fc"]].corr().iloc[0, 1])
    d0 = d0.copy()
    d0["fz"] = d0["fc"] == 0
    out["grid0_fc_zero_vs_not"] = d0.groupby("fz").agg(n=("slip", "size"), slip=("slip", "mean"),
                                                         r5_20=("r5_20", "mean"), r0_20=("r0_20", "mean"))
    return out
