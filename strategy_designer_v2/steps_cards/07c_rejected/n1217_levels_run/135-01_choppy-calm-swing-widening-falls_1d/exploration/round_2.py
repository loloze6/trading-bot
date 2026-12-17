def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            raw = b.get("debug_info.components.swing_widening.last_history_value")
            raw = pd.to_numeric(raw, errors="coerce") if raw is not None else pd.Series(np.nan, index=b.index)
            past10 = c / c.shift(10) - 1
            past5 = c / c.shift(5) - 1
            n = len(b)
            for h in (3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, fwd=fwd.iloc[i], raw=raw.iloc[i],
                                     fc=float(b["forecast"].iloc[i]), p10=past10.iloc[i], p5=past5.iloc[i],
                                     reg=f'{b["regime_trend"].iloc[i]} {b["regime_agitation"].iloc[i]}',
                                     yr=pd.to_datetime(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows).dropna(subset=["fwd"])
    d["ex"] = d["fwd"] - d.groupby(["coin", "h"])["fwd"].transform("mean")
    cc = d[d.reg == "choppy calm"].copy()
    out = {}
    def summ(g):
        g = g.dropna(subset=["fc"])
        if len(g) < 8: return pd.Series(dict(n=len(g)))
        sl = stats.linregress(-g["fc"], g["ex"])
        return pd.Series(dict(n=len(g), mean_ex=g["ex"].mean(), t_mean=stats.ttest_1samp(g["ex"], 0).statistic,
                              slope_ex_on_minusfc=sl.slope, t=sl.slope / sl.stderr))
    out["cc_by_h"] = cc.groupby("h").apply(summ).round(4)
    cc["fcb"] = pd.cut(-cc["fc"], [-0.01, 0.01, 2, 6, 25], labels=["0", "0-2", "2-6", ">6"])
    out["cc_fcbin_h"] = cc.groupby(["h", "fcb"])["ex"].agg(["count", "mean"]).unstack(0).round(4)
    c10 = cc[cc.h == 10].dropna(subset=["p10"]).copy()
    c10["past"] = np.where(c10["p10"] > 0, "past10 up", "past10 down")
    c10["on"] = np.where(c10["fc"] < 0, "widening", "flat")
    out["cc_h10_past_x_on"] = c10.groupby(["past", "on"])["ex"].agg(["count", "mean", "std"]).round(4)
    w = c10[c10.fc < 0]
    for nm, g in w.groupby("past"):
        sl = stats.linregress(-g["fc"], g["ex"])
        out[f"h10 widening {nm}: slope ex on -fc"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
    out["cc_h10_widening_year"] = w.groupby("yr")["ex"].agg(["count", "mean"]).round(4)
    out["cc_h10_widening_coin"] = w.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["cc_h10_widening_window"] = w.groupby("w")["ex"].agg(["count", "mean"]).round(4)
    # rebound: widening after a fall -> later rise? signed by past
    c10["sig"] = (-c10["fc"]) * -np.sign(c10["p10"])
    sl = stats.linregress(c10["sig"], c10["ex"])
    out["cc_h10 ex on widening x (-sign past10)"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(c10)}"
    c20 = cc[cc.h == 20].dropna(subset=["p10"]).copy()
    c20["sig"] = (-c20["fc"]) * -np.sign(c20["p10"])
    sl = stats.linregress(c20["sig"], c20["ex"])
    out["cc_h20 ex on widening x (-sign past10)"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(c20)}"
    return out
