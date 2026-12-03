import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    out = {}
    H = 5
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].values
            idx = np.arange(0, len(c) - H, H)
            rets.extend(list(c[idx + H] / c[idx] - 1))
        drift[coin] = (np.mean(rets), np.std(rets, ddof=1))
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            rng = (df["high"] - df["low"]) / df["close"]
            ratio = rng / rng.shift(1).rolling(20).mean()
            ret = df["close"].pct_change()
            sd90 = ret.rolling(90, min_periods=60).std()
            rsw = rng / sd90
            r1 = ret
            cc = df["regime_trend"].eq("choppy") & df["regime_agitation"].eq("calm")
            fc = df["forecast"].values
            alloc = df["postRebalance_current_allocation"].values
            c = df["close"].values
            ts = pd.to_datetime(df["timestamp"])
            n = len(df)
            for i in range(n - H):
                if not cc.iloc[i] or np.isnan(ratio.iloc[i]) or np.isnan(r1.iloc[i]):
                    continue
                fr = c[i + H] / c[i] - 1
                m, s = drift[coin]
                rows.append(dict(coin=coin, window=w, pos=i, off=i % H, year=ts.iloc[i].year,
                                 day=ts.iloc[i].floor("D"), ratio=ratio.iloc[i], rsw=rsw.iloc[i],
                                 r1=r1.iloc[i], fc=fc[i], alloc=alloc[i], ex=fr - m, tot=fr,
                                 prevfc=fc[i - 1] if i > 0 else 0.0))
    d = pd.DataFrame(rows)
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(g), ex_mean=g["ex"].mean(), tot_mean=g["tot"].mean(), t=t))
    d["wide"] = d["ratio"] > 1
    d["down"] = d["r1"] < 0
    out["by_offset_widedown_vs_narrowdown"] = d.groupby(["off", "wide", "down"]).apply(summ)
    # the backtest's signal bars: forecast >0 and previous 0 (new signal)
    sig = d[(d["fc"] > 0)]
    out["fc_pos_by_offset"] = sig.groupby("off").apply(summ)
    newsig = d[(d["fc"] > 0) & (d["prevfc"] <= 0)]
    out["new_signal_by_offset"] = newsig.groupby("off").apply(summ)
    # wide down days with fc==0 (missed by standardisation)
    wd = d[d["wide"] & d["down"]]
    out["widedown_fc_zero_vs_pos"] = wd.groupby([wd["fc"] > 0, "off"]).apply(summ)
    # graded within down days, offset 0 grid; ratio quintiles across all offsets reported per offset 0 and 2
    for o in [0, 2]:
        g = d[d["off"] == o].copy()
        g["rq"] = pd.qcut(g["ratio"], 4, labels=False, duplicates="drop")
        out[f"off{o}_ratio_quartile"] = g.groupby("rq").apply(summ)
        g2 = g.dropna(subset=["rsw"]).copy()
        g2["sq"] = pd.qcut(g2["rsw"], 4, labels=False, duplicates="drop")
        out[f"off{o}_range_vs_swing_quartile"] = g2.groupby("sq").apply(summ)
    sl = []
    for o in range(H):
        g = d[d["off"] == o]
        a = stats.linregress(np.log(g["ratio"]), g["ex"])
        g2 = g.dropna(subset=["rsw"])
        b = stats.linregress(np.log(g2["rsw"]), g2["ex"])
        sl.append(dict(off=o, n=len(g), slope_logratio=a.slope, t=a.slope / a.stderr,
                       slope_logrsw=b.slope, t_rsw=b.slope / b.stderr))
    out["slopes_by_offset"] = pd.DataFrame(sl)
    out["year_wide_vs_narrow_off0"] = d[d["off"] == 0].groupby(["year", "wide"]).apply(summ)
    out["coin_wide_vs_narrow_all_off_mean"] = d.groupby(["coin", "wide"])["ex"].agg(["count", "mean"])
    return out
