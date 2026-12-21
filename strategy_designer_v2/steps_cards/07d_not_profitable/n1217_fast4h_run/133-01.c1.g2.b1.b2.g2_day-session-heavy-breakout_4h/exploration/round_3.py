import numpy as np, pandas as pd

def explore(data):
    out = {}
    cs = []; base = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].values
            allr.append(np.r_[c[3:] / c[:-3] - 1, [np.nan] * 3][::3])
        allr = np.concatenate(allr); drift = np.nanmean(allr); usual = np.nanstd(allr)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            fwd = np.r_[c[3:] / c[:-3] - 1, [np.nan] * 3]
            hi6 = b["high"].shift(1).rolling(6).max()
            # after bar 1: close of next bar relative to the broken level; remaining 2-bar return from bar1 close
            nxt_close = np.r_[c[1:], [np.nan]]
            rem2 = np.r_[c[3:] / c[1:-2] - 1 if len(c) > 3 else [], [np.nan] * 3][:len(c)]
            lvl = hi6.values
            sig = (b["forecast"] > 0) & (b["forecast"].shift(1).fillna(0) <= 0)
            df = pd.DataFrame({"cell": np.arange(len(b)) // 3, "sig": sig, "ex": fwd - drift,
                               "back_below": nxt_close < lvl, "rem2": rem2 - 2 * drift / 3,
                               "trend": b.regime_trend, "agit": b.regime_agitation,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            cs.append(df[df.sig].groupby("cell").head(1))
            base.append(df.iloc[::3])
    C = pd.concat(cs).dropna(subset=["ex"]); B = pd.concat(base).dropna(subset=["ex"])
    def tday(x, col="ex"):
        x = x.dropna(subset=[col]); n = len(x); m = x[col].mean()
        dev = (x[col] - m).groupby(x.day).sum(); G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / n if G > 1 else np.nan
        return pd.Series({"n": n, "days": G, "mean%": m * 100, "t": m / se if se else np.nan,
                          "sd%": x[col].std() * 100, "p05%": x[col].quantile(0.05) * 100})
    out["cases: next bar closes back below broken high -> remaining 2 bars"] = C.groupby("back_below").apply(lambda x: tday(x, "rem2"))
    out["cases by back_below, full 3-bar"] = C.groupby("back_below").apply(tday)
    out["base grid falling vs other (no signal)"] = B.groupby(B.trend == "falling").apply(tday)
    out["cases falling vs other"] = C.groupby(C.trend == "falling").apply(tday)
    # book daily on falling days only vs other, by prev-close trend
    rows = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").agg(trend=("regime_trend", "last")).reset_index()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.merge(last, on="day", how="left"); dd["ptrend"] = dd.trend.shift(1)
            dd["wn"] = int(w[1:]); rows.append(dd)
    D = pd.concat(rows).dropna(subset=["book_return"])
    res = {}
    for name, sel in {"falling": D.ptrend == "falling", "not choppy": D.ptrend.isin(["falling", "rising"]),
                      "rising": D.ptrend == "rising", "all": D.ptrend.notna() | D.ptrend.isna()}.items():
        bk = D[sel].groupby(["wn", "day"]).book_return.mean().reset_index().sort_values(["wn", "day"])
        v = (1 + bk.book_return).cumprod().values; dd_ = (v / np.maximum.accumulate(v) - 1).min()
        yr = v[-1] ** (365 / len(bk)) - 1
        res[name] = {"days": len(bk), "sharpe": bk.book_return.mean() / bk.book_return.std() * np.sqrt(365),
                     "yearly": yr, "maxDD": dd_, "calmar": yr / -dd_}
    out["book on regime days"] = pd.DataFrame(res).T
    return out
