def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # coin mean h-bar return over all windows (non-overlapping grid), per coin
    def coin_mean(c, h):
        v = []
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            fr = b["close"].shift(-h) / b["close"] - 1
            v.append(fr.iloc[np.arange(0, len(b), h)].dropna())
        return pd.concat(v).mean()
    # daily: decompose next-day return by realised vol vs forecast, inside rising calm, in-position days
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            b["nret"] = b["close"].shift(-1) / b["close"] - 1
            r1 = b["close"].pct_change()
            b["vol20"] = r1.rolling(20, min_periods=15).std()
            b["vol60"] = r1.rolling(60, min_periods=30).std()
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret5"] = b["close"] / b["close"].shift(5) - 1
            b["volratio"] = b["vol20"] / b["vol60"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["w"] = w; b["coin"] = c
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["i"] = np.arange(len(b))
            for h in [1, 10]:
                b[f"fr{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b[b.inreg])
    df = pd.concat(rows)
    df["pos"] = df["postRebalance_current_allocation"]
    d = df[df.pos.abs() > 1e-6].dropna(subset=["nret", "sizing_realised_vol"])
    out["corr_daily_inpos"] = pd.Series({
        "pos_vs_nret": d[["pos", "nret"]].corr().iloc[0, 1],
        "forecast_vs_nret": d[["forecast", "nret"]].corr().iloc[0, 1],
        "invvol_vs_nret": np.corrcoef(1 / d.sizing_realised_vol, d.nret)[0, 1],
        "vol20_vs_nret": d[["vol20", "nret"]].corr().iloc[0, 1],
        "volratio_vs_nret": d[["volratio", "nret"]].dropna().corr().iloc[0, 1],
        "n": len(d)})
    # 10-day non-overlapping grid, all rising calm bars, groupings
    g10 = df[(df.i % 10 == 0)].dropna(subset=["fr10"]).copy()
    g10["ex"] = g10.apply(lambda x: x.fr10, axis=1)
    cm = {c: coin_mean(c, 10) for c in bars}
    g10["ex"] = g10.fr10 - g10.coin.map(cm)
    res = {}
    for var in ["vol20", "volratio", "ret20", "ret5", "forecast"]:
        s = g10.dropna(subset=[var]).copy()
        s["t"] = pd.qcut(s[var].rank(method="first"), 3, labels=["low", "mid", "high"])
        gg = s.groupby("t").ex
        hi = s[s.t == "high"].ex; lo = s[s.t == "low"].ex
        res[var] = {"low_bps": gg.mean()["low"] * 1e4, "mid_bps": gg.mean()["mid"] * 1e4, "high_bps": gg.mean()["high"] * 1e4,
                    "t_high_minus_low": stats.ttest_ind(hi, lo, equal_var=False).statistic,
                    "slope_t": stats.linregress(s[var], s.ex).slope / stats.linregress(s[var], s.ex).stderr, "n": len(s)}
    out["grid10_terciles_excess"] = pd.DataFrame(res).T
    out["grid10_overall"] = pd.Series({"n": len(g10), "mean_fr10_bps": g10.fr10.mean() * 1e4, "mean_ex_bps": g10.ex.mean() * 1e4,
                                      "t_ex": stats.ttest_1samp(g10.ex, 0).statistic})
    # by coin and year in the grid
    out["grid10_by_coin"] = g10.groupby("coin").agg(n=("ex", "size"), ex_bps=("ex", lambda x: x.mean() * 1e4))
    out["grid10_by_year"] = g10.groupby("yr").agg(n=("ex", "size"), ex_bps=("ex", lambda x: x.mean() * 1e4), fr_bps=("fr10", lambda x: x.mean() * 1e4))
    # book: share of gain from largest days
    df2 = df.dropna(subset=["nret"]).copy(); df2["gain"] = df2.pos * df2.nret
    srt = df2.gain.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total": srt.sum(), "top10": srt.head(10).sum(), "top20": srt.head(20).sum(),
                                      "bottom10": srt.tail(10).sum(), "n": len(srt)})
    return out
