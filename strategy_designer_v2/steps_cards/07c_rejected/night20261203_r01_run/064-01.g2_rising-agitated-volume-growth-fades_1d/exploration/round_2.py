def explore(data):
    import numpy as np, pandas as pd, json, ast
    from scipy import stats
    bars = data["bars"]
    hs = [1, 3, 5, 10, 20]
    drift = {}
    for coin, wins in bars.items():
        for h in hs:
            vals = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
    def raw_val(x):
        try:
            if isinstance(x, str):
                try: d = json.loads(x)
                except Exception: d = ast.literal_eval(x)
            else: d = x
            return float(d["vol_growth"]["last_history_value"])
        except Exception:
            return np.nan
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if "debug_info.components.vol_growth.last_history_value" in df.columns:
                raw = df["debug_info.components.vol_growth.last_history_value"].astype(float)
            else:
                raw = df["debug_info.components"].map(raw_val)
            c = df["close"].values
            ts = pd.to_datetime(df["timestamp"])
            fc = df["forecast"].values
            ra = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")).values
            # days since regime period started
            age = np.zeros(len(df)); a = 0
            for i in range(len(df)):
                a = a + 1 if ra[i] else 0; age[i] = a
            for h in hs:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not ra[i]:
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=ts.iloc[i].year, raw=raw.iloc[i], fc=fc[i],
                                     r=r, ex=r - drift[(coin, h)], day=ts.iloc[i].normalize(), age=age[i]))
    R = pd.DataFrame(rows)
    out["raw_nonmissing_share_by_h"] = R.groupby("h")["raw"].apply(lambda s: s.notna().mean())
    s = []
    for h in hs:
        d = R[R.h == h]
        rho_fc = stats.spearmanr(d.fc, d.ex)[0]
        dr = d.dropna(subset=["raw"])
        rho_raw = stats.spearmanr(dr.raw, dr.ex)[0] if len(dr) > 10 else np.nan
        sh = d[d.fc < 0]; lg = d[d.fc > 0]
        # short side: excess in short direction
        ss = -sh.ex
        t_sh = ss.mean() / (ss.std() / np.sqrt(len(ss)))
        lgx = lg.ex
        t_lg = lgx.mean() / (lgx.std() / np.sqrt(len(lgx)))
        dd = d.copy(); dd["q"] = pd.qcut(dd.fc.rank(method="first"), 5, labels=False)
        g = dd.groupby("q")["ex"].mean()
        tq = stats.ttest_ind(dd[dd.q == 0].ex, dd[dd.q == 4].ex, equal_var=False).statistic
        s.append(dict(h=h, n=len(d), days=d.day.nunique(), rho_fc=rho_fc, rho_raw=rho_raw, n_raw=len(dr),
                      n_short=len(sh), short_ex_mean=ss.mean(), t_short=t_sh, n_long=len(lg),
                      long_ex_mean=lgx.mean(), t_long=t_lg,
                      fcq0_mostshort=g[0], fcq1=g[1], fcq2=g[2], fcq3=g[3], fcq4_mostlong=g[4], t_q0_minus_q4=tq,
                      mean_r=d.r.mean(), mean_ex=d.ex.mean()))
    out["fc_by_horizon"] = pd.DataFrame(s)
    d5 = R[R.h == 5].copy()
    d5["side"] = np.where(d5.fc < 0, "short", "long")
    out["h5_coin_side_ex"] = d5.pivot_table(index="coin", columns="side", values="ex", aggfunc=["mean", "count"])
    out["h5_year_side_ex"] = d5.pivot_table(index="year", columns="side", values="ex", aggfunc=["mean", "count"])
    d5["agebin"] = pd.cut(d5.age, [0, 20, 60, 120, 10000], labels=["<=20", "21-60", "61-120", ">120"])
    out["h5_age_side_ex"] = d5.pivot_table(index="agebin", columns="side", values="ex", aggfunc=["mean", "count"])
    # raw vs fc relation
    dr = d5.dropna(subset=["raw"])
    out["h5_corr_raw_fc"] = float(stats.spearmanr(dr.raw, dr.fc)[0]) if len(dr) > 10 else np.nan
    dr = dr.copy(); dr["rq"] = pd.qcut(dr.raw, 5, labels=False)
    out["h5_raw_quintile_ex"] = dr.groupby("rq")["ex"].agg(["mean", "count"])
    return out
