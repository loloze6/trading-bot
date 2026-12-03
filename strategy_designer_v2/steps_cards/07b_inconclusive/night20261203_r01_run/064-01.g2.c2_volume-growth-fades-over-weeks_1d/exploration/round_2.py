def explore(data):
    import numpy as np, pandas as pd, json, ast
    from scipy import stats
    bars = data["bars"]
    hs = [10, 20, 30, 40]
    out = {}
    def parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            for f in (json.loads, ast.literal_eval):
                try:
                    return f(x)
                except Exception:
                    pass
        return None
    def raw_of(x):
        d = parse(x)
        if not d:
            return np.nan
        c = d.get("vol_growth") if isinstance(d, dict) else None
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan
    drift = {}
    usual = {}
    rows = []
    samp = None
    for coin, wins in bars.items():
        for h in hs:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
            usual[(coin, h)] = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if samp is None:
                samp = str(df["debug_info.components"].dropna().iloc[0])[:300] if df["debug_info.components"].notna().any() else "none"
            raw = df["debug_info.components"].apply(raw_of).values
            c = df["close"].values
            inreg = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")).values
            fc = df["forecast"].values
            ts = pd.to_datetime(df["timestamp"])
            for h in hs:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not inreg[i] or pd.isna(fc[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                     fc=fc[i], raw=raw[i], ex=r - drift[(coin, h)],
                                     st=(r - drift[(coin, h)]) / usual[(coin, h)], r=r))
    d = pd.DataFrame(rows)
    out["sample_components"] = samp
    out["raw_nonmissing_share"] = float(d["raw"].notna().mean())
    def reg(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 5 or g[x].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr))
    out["slope_raw_by_h"] = d.groupby("h").apply(lambda g: reg(g, "raw"))
    out["corr_fc_raw"] = d.groupby("h").apply(lambda g: g[["fc", "raw"]].corr().iloc[0, 1])
    # short side: volume grew (raw>0) — graded within?
    def short_side(g):
        s = g[g.raw > 0].dropna(subset=["raw"])
        res = dict(n=len(s), mean_ex=s.ex.mean(), mean_raw_ret=s.r.mean(), mean_strength=-s.st.mean())
        res["t_mean"] = s.ex.mean() / (s.ex.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan
        if len(s) > 4:
            lr = stats.linregress(s.raw, s.ex)
            res["slope_in_short"] = lr.slope; res["t_slope_in_short"] = lr.slope / lr.stderr
        return pd.Series(res)
    out["short_side_raw_gt0_by_h"] = d.groupby("h").apply(short_side)
    d20 = d[d.h == 20]
    out["h20_raw_by_coin"] = d20.groupby("coin").apply(lambda g: reg(g, "raw"))
    out["h20_raw_by_year"] = d20.groupby("year").apply(lambda g: reg(g, "raw"))
    d40 = d[d.h == 40]
    out["h40_raw_by_coin"] = d40.groupby("coin").apply(lambda g: reg(g, "raw"))
    q = d20.dropna(subset=["raw"]).copy()
    q["qr"] = pd.qcut(q["raw"].rank(method="first"), 4, labels=False)
    out["h20_raw_quartile"] = q.groupby("qr").agg(n=("ex", "size"), raw=("raw", "mean"), mean_ex=("ex", "mean"), mean_r=("r", "mean"))
    q = d[d.h == 40].dropna(subset=["raw"]).copy()
    q["qr"] = pd.qcut(q["raw"].rank(method="first"), 3, labels=False)
    out["h40_raw_tercile"] = q.groupby("qr").agg(n=("ex", "size"), raw=("raw", "mean"), mean_ex=("ex", "mean"), mean_r=("r", "mean"))
    return out
