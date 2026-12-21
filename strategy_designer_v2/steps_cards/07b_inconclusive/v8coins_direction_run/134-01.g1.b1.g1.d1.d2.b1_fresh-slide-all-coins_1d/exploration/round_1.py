def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    H = 20
    out = {}
    cases = []
    fc_vals = []
    drift_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            # grid returns for drift
            for i in range(0, len(b) - H, H):
                drift_rows.append((coin, c[i + H] / c[i] - 1))
            f = b["forecast"].fillna(0).values
            fc_vals += list(f[f < 0])
            # raw component
            raw = np.full(len(b), np.nan)
            if "debug_info.components" in b.columns:
                for i, v in enumerate(b["debug_info.components"].values):
                    try:
                        d = v if isinstance(v, dict) else (json.loads(v) if isinstance(v, str) else None)
                    except Exception:
                        try:
                            d = ast.literal_eval(v)
                        except Exception:
                            d = None
                    if isinstance(d, dict):
                        x = d.get("slide_after_sharp_fall", {})
                        if isinstance(x, dict) and "last_history_value" in x:
                            try: raw[i] = float(x["last_history_value"])
                            except Exception: pass
            r = pd.Series(c).pct_change()
            sig = r.rolling(20).std()
            level = 0.0
            seen = set()
            for i in range(len(b)):
                if f[i] >= 0:
                    level = 0.0
                    continue
                if f[i] <= level - 2:
                    level = f[i]
                    cell = i // H
                    if cell in seen or i + H >= len(b):
                        continue
                    seen.add(cell)
                    ret = c[i + H] / c[i] - 1
                    # recomputed slide in sigma and prior 60 fall
                    slide = np.nan; prior = np.nan; falld = np.nan
                    if i >= 2 and not np.isnan(sig.iloc[i - 2]) if i >= 2 else False:
                        slide = (c[i - 2] - c[i]) / c[i - 2] / sig.iloc[i - 2]
                        falld = -r.iloc[i - 2] / sig.iloc[i - 3] if i >= 3 else np.nan
                    if i - 2 - 60 >= 0:
                        prior = c[i - 2] / c[i - 62] - 1
                    cases.append(dict(coin=coin, window=w, ts=b["timestamp"].iloc[i], f=f[i], raw=raw[i],
                                      ret=ret, slide=slide, prior=prior, falld=falld,
                                      year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    dr = pd.DataFrame(drift_rows, columns=["coin", "r"])
    drift = dr.groupby("coin")["r"].mean()
    cs = pd.DataFrame(cases)
    cs["ex"] = -(cs["ret"] - cs["coin"].map(drift))
    cs["day"] = pd.to_datetime(cs["ts"]).dt.floor("D")
    def tday(s, d):
        g = pd.DataFrame({"x": s - s.mean(), "d": d}).groupby("d")["x"].sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / (D - 1)) / len(s) if D > 1 else np.nan
        return s.mean() / se if se else np.nan
    out["n_cases_explore"] = len(cs)
    out["mean_ex, t_day"] = f"{cs['ex'].mean():.4f}, {tday(cs['ex'], cs['day']):.2f}, days {cs['day'].nunique()}"
    fv = pd.Series(fc_vals)
    out["forecast_short_dist"] = fv.describe()
    out["share_forecast_at_-20"] = float((fv <= -19.99).mean())
    out["case_forecast_dist"] = cs["f"].describe()
    out["case_raw_dist"] = cs["raw"].describe()
    def grp(col, q=2):
        s = cs.dropna(subset=[col])
        if len(s) < 6: return "too few"
        s = s.assign(bin=pd.qcut(s[col].rank(method="first"), q, labels=False))
        return s.groupby("bin").agg(n=("ex", "size"), lo=(col, "min"), hi=(col, "max"), mean_ex=("ex", "mean"),
                                    hit=("ex", lambda x: (x > 0).mean()))
    out["by_absforecast_half"] = grp("f")
    out["by_raw_half"] = grp("raw")
    out["by_slide_tercile"] = grp("slide", 3)
    out["by_prior60_tercile"] = grp("prior", 3)
    out["by_falldepth_half"] = grp("falld")
    out["by_coin"] = cs.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"), hit=("ex", lambda x: (x > 0).mean()))
    out["by_window"] = cs.groupby("window").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    out["by_year"] = cs.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    out["corr_ex"] = cs[["ex", "f", "raw", "slide", "prior", "falld"]].corr(method="spearman")["ex"]
    return out
