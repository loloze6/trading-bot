import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    # ---- book daily returns, mean over coins per day, chained in window order
    rows = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").agg(trend=("regime_trend", "last"), agit=("regime_agitation", "last"),
                                        alloc=("postRebalance_current_allocation", "last"),
                                        inpos=("postRebalance_current_allocation", lambda s: (s.abs() > 1e-9).any()))
            last["prev_trend"] = last["trend"].shift(1)
            last["prev_agit"] = last["agit"].shift(1)
            dd = d.copy()
            dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.merge(last.reset_index(), on="day", how="left")
            dd["coin"] = coin; dd["w"] = w; dd["wn"] = int(w[1:])
            rows.append(dd)
    D = pd.concat(rows)
    D = D.dropna(subset=["book_return"])
    bk = D.groupby(["wn", "day"]).agg(r=("book_return", "mean"), h=("coin_return", "mean")).reset_index().sort_values(["wn", "day"])
    v = (1 + bk["r"]).cumprod().values
    peak = np.maximum.accumulate(v)
    ddown = v / peak - 1
    bk["dd"] = ddown
    out["book overall"] = pd.Series({"days": len(bk), "mean bps": bk.r.mean() * 1e4, "sd bps": bk.r.std() * 1e4,
                                     "sharpe": bk.r.mean() / bk.r.std() * np.sqrt(365),
                                     "maxDD": ddown.min(),
                                     "yearly": v[-1] ** (365 / len(bk)) - 1})
    # drawdown episodes
    ep = []; i = 0; n = len(v)
    pk_idx = 0
    eps = []
    cur_start = None
    for k in range(n):
        if ddown[k] == 0:
            if cur_start is not None:
                seg = ddown[cur_start:k]
                eps.append((cur_start, k - 1, seg.min(), cur_start + seg.argmin()))
                cur_start = None
        else:
            if cur_start is None: cur_start = k
    if cur_start is not None:
        seg = ddown[cur_start:]
        eps.append((cur_start, n - 1, seg.min(), cur_start + seg.argmin()))
    eps = sorted(eps, key=lambda e: e[2])[:5]
    tab = []
    for (s, e, m, t) in eps:
        sub = bk.iloc[s:t + 1]
        keyset = set(zip(sub.wn, sub.day))
        Ds = D[[ (a, b) in keyset for a, b in zip(D.wn, D.day)]]
        tab.append({"depth": m, "days to trough": t - s + 1, "windows": "w%d-w%d" % (sub.wn.min(), sub.wn.max()),
                    "book sum": sub.r.sum(), "hold sum": sub.h.sum(),
                    "share coin-days in pos": Ds.inpos.mean(),
                    "share inpos rising": (Ds[Ds.inpos == True].prev_trend == "rising").mean(),
                    "share inpos falling": (Ds[Ds.inpos == True].prev_trend == "falling").mean(),
                    "share inpos agitated": (Ds[Ds.inpos == True].prev_agit == "agitated").mean()})
    out["deepest falls"] = pd.DataFrame(tab)
    # book contribution by regime of previous close
    D["box"] = D.prev_trend.astype(str) + "_" + D.prev_agit.astype(str)
    g = D.groupby("box").agg(coin_days=("book_return", "size"), mean_bps=("book_return", lambda s: s.mean() * 1e4),
                             sum_ret=("book_return", "sum"), share_inpos=("inpos", "mean"))
    out["book by box (prev close)"] = g
    out["book by year"] = bk.assign(y=pd.to_datetime(bk.day).dt.year).groupby("y").agg(
        days=("r", "size"), mean_bps=("r", lambda s: s.mean() * 1e4), hold_bps=("h", lambda s: s.mean() * 1e4),
        worst_dd=("dd", "min"))
    # ---- cases: signal bars on 3-bar grid
    cs = []; base = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].values
            f = np.r_[c[3:] / c[:-3] - 1, [np.nan] * 3]
            allr.append(f[::3])
        allr = np.concatenate(allr); drift = np.nanmean(allr); usual = np.nanstd(allr)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            fwd = np.r_[c[3:] / c[:-3] - 1, [np.nan] * 3]
            hi6 = b["high"].shift(1).rolling(6).max()
            vr = b["volume"] / b["volume"].shift(1).rolling(30).mean()
            r1 = b["close"].pct_change()
            r6 = b["close"] / b["close"].shift(6) - 1
            ret30 = b["close"] / b["close"].shift(180) - 1  # 30 days
            hr = pd.to_datetime(b["timestamp"]).dt.hour
            sig = (b["forecast"] > 0) & (b["forecast"].shift(1).fillna(0) <= 0)
            cell = np.arange(len(b)) // 3
            df = pd.DataFrame({"cell": cell, "sig": sig, "ex": fwd - drift, "z": (fwd - drift) / usual,
                               "trend": b.regime_trend, "agit": b.regime_agitation,
                               "depth": b["close"] / hi6 - 1, "vr": vr, "r6": r6, "ret30": ret30,
                               "fc": b["forecast"], "hr": hr, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "coin": coin, "w": w})
            cs.append(df[df.sig].groupby("cell").head(1))
            base.append(df.iloc[::3])
    C = pd.concat(cs).dropna(subset=["ex"]); B = pd.concat(base).dropna(subset=["ex"])
    def tday(x):
        s = x.groupby(x.day).ex.sum(); n = len(x)
        m = x.ex.mean()
        dev = (x.ex - m).groupby(x.day).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / n if G > 1 else np.nan
        return pd.Series({"n": n, "days": G, "mean%": m * 100, "t": m / se if se else np.nan, "z": x.z.mean()})
    out["cases overall"] = tday(C)
    out["cases by trend"] = C.groupby("trend").apply(tday)
    out["cases by agit"] = C.groupby("agit").apply(tday)
    out["base grid by trend (no condition)"] = B.groupby("trend").apply(tday)
    C["r6q"] = pd.qcut(C.r6, 4, labels=False)
    out["cases by prior 24h return quartile"] = C.groupby("r6q").apply(tday)
    C["depq"] = pd.qcut(C.depth, 4, labels=False)
    out["cases by depth quartile"] = C.groupby("depq").apply(tday)
    C["vrq"] = pd.qcut(C.vr, 4, labels=False)
    out["cases by volume ratio quartile"] = C.groupby("vrq").apply(tday)
    C["r30q"] = pd.qcut(C.ret30, 4, labels=False)
    out["cases by 30d return quartile"] = C.groupby("r30q").apply(tday)
    # trades
    T = pd.concat([t for ws in data["trades"].values() for t in ws.values()])
    out["trades"] = pd.Series({"n": len(T), "mean gross%": T.profit_loss_percent.mean(), "mean net%": T.net_profit_loss_percent.mean(),
                               "win share net": (T.net_profit_loss_percent > 0).mean(),
                               "median dur h": T.duration_minutes.median() / 60})
    return out
