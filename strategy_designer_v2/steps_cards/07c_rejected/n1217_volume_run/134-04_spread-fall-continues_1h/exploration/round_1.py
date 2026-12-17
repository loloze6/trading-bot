def explore(data):
    import numpy as np, pandas as pd
    from numpy.lib.stride_tricks import sliding_window_view as swv
    H = [24, 48, 96]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].values.astype(float); v = b["volume"].values.astype(float)
            n = len(c)
            if n < 200: continue
            ret24 = np.full(n, np.nan); ret24[24:] = c[24:] / c[:-24] - 1
            top3 = np.full(n, np.nan); medm = np.full(n, np.nan)
            sw = swv(v, 24)
            srt = np.sort(sw, axis=1)
            tot = sw.sum(1)
            with np.errstate(all="ignore"):
                top3[23:] = srt[:, -3:].sum(1) / tot
                medm[23:] = np.median(sw, 1) / (tot / 24)
            vs = pd.Series(v)
            relvol = (vs.rolling(24).sum() / (vs.rolling(720, min_periods=240).sum() / 30)).values
            sd24 = pd.Series(ret24).rolling(720, min_periods=240).std().values
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                idx = np.arange(0, n - h, h)
                fwd = c[idx + h] / c[idx] - 1
                rows.append(pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd,
                    "ret24": ret24[idx], "z": ret24[idx] / sd24[idx], "top3": top3[idx],
                    "medm": medm[idx], "relvol": relvol[idx],
                    "day": ts.iloc[idx].dt.floor("D").values,
                    "year": ts.iloc[idx].dt.year.values,
                    "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx]}))
    d = pd.concat(rows, ignore_index=True)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["un"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["z", "top3", "un", "relvol"])
    # evenness rank within coin (high = even)
    d["even_pct"] = 1 - d.groupby(["coin", "h"])["top3"].rank(pct=True)
    def st(g):
        x = g["un"]; m = x.mean()
        ds = (x - m).groupby(g["day"]).sum()
        t = x.sum() / np.sqrt((ds ** 2).sum()) if len(ds) > 1 else np.nan
        return pd.Series({"n": len(x), "mean_un%": 100 * m, "t_day": t})
    out = {}
    for h in H:
        dd = d[d.h == h].copy()
        dd["side"] = np.where(dd.ret24 < 0, "fall", "rise")
        dd["evenQ"] = pd.cut(dd.even_pct, [0, .2, .4, .6, .8, 1.0], labels=["burst", "q2", "q3", "q4", "even"], include_lowest=True)
        dd["zT"] = dd.groupby("side")["z"].transform(lambda s: pd.qcut(s.abs(), 3, labels=["small", "mid", "large"]))
        out[f"h{h} side x even (long-signed un)"] = dd.groupby(["side", "evenQ"]).apply(st)
        if h == 48:
            out["h48 side x size x even(burst/even)"] = dd[dd.evenQ.isin(["burst", "even"])].groupby(["side", "zT", "evenQ"]).apply(st)
            out["h48 plan situation (fall, top3<=.25) by year"] = dd[(dd.ret24 < 0) & (dd.top3 <= .25)].groupby("year").apply(st)
            out["h48 plan situation by trend/agit"] = dd[(dd.ret24 < 0) & (dd.top3 <= .25)].groupby(["trend", "agit"]).apply(st)
            out["h48 plan situation by coin"] = dd[(dd.ret24 < 0) & (dd.top3 <= .25)].groupby("coin").apply(st)
            out["h48 share top3<=.25"] = float((dd.top3 <= .25).mean())
            # regression per side: un ~ z + even_pct + z*even + log relvol
            for s in ["fall", "rise"]:
                g = dd[dd.side == s]
                X = np.column_stack([np.ones(len(g)), g.z, g.even_pct - .5, g.z * (g.even_pct - .5), np.log(g.relvol)])
                y = g.un.values
                beta, *_ = np.linalg.lstsq(X, y, rcond=None)
                r = y - X @ beta
                cov = np.linalg.inv(X.T @ X) * (r @ r) / (len(y) - X.shape[1])
                out[f"h48 OLS {s}"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))},
                    index=["const", "z24", "even", "z*even", "logrelvol"])
    return out
