import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 2, 3, 5, 10]
    coin_mean = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = (np.mean(rs), np.std(rs, ddof=1))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            rng = (df["high"] - df["low"])
            rx = rng / rng.rolling(20, min_periods=20).mean() - 1
            dirn = np.sign(df["close"] - df["open"])
            c = df["close"].values
            ts = pd.to_datetime(df["timestamp"])
            for h in H:
                for i in range(0, len(c) - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, day=ts.iloc[i].normalize(),
                                     year=ts.iloc[i].year,
                                     reg=(df["regime_trend"].iloc[i] == "choppy") and (df["regime_agitation"].iloc[i] == "calm"),
                                     trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                     f=df["forecast"].iloc[i], rx=rx.iloc[i], dirn=dirn.iloc[i],
                                     ret=c[i + h] / c[i] - 1,
                                     ex=c[i + h] / c[i] - 1 - coin_mean[(coin, h)][0],
                                     z=(c[i + h] / c[i] - 1 - coin_mean[(coin, h)][0]) / coin_mean[(coin, h)][1]))
    d = pd.DataFrame(rows)
    out = {}
    def tday(x):
        g = x.groupby("day")["ex"].sum()
        n = len(x)
        m = x["ex"].mean()
        dev = (x["ex"] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series(dict(n=n, days=x["day"].nunique(), mean_ex=m, t=m / se if se > 0 else np.nan, mean_ret=x["ret"].mean(), mean_z=x["z"].mean()))
    r = d[d.reg]
    # by horizon and forecast group
    r = r.assign(fg=np.where(r.f > 0, "pos", "zero"))
    out["by_h_fgroup"] = r.groupby(["h", "fg"]).apply(tday)
    # terciles of rx in regime, h=2 and h=5
    rr = r[r.rx.notna()].copy()
    rr["rxq"] = rr.groupby("h")["rx"].transform(lambda s: pd.qcut(s, 4, labels=False))
    out["by_h_rxquart"] = rr[rr.h.isin([1, 2, 5, 10])].groupby(["h", "rxq"]).apply(tday)
    # spearman rx vs ex
    out["spearman_rx_ex"] = rr.groupby("h").apply(lambda x: pd.Series(dict(rho=stats.spearmanr(x.rx, x.ex)[0], p=stats.spearmanr(x.rx, x.ex)[1])))
    p2 = r[(r.h == 2) & (r.f > 0)]
    out["h2_pos_by_coin"] = p2.groupby("coin").apply(tday)
    out["h2_pos_by_year"] = p2.groupby("year").apply(tday)
    out["h2_pos_by_dir"] = p2.groupby("dirn").apply(tday)
    p5 = r[(r.h == 5) & (r.f > 0)]
    out["h5_pos_by_coin"] = p5.groupby("coin").apply(tday)
    out["h5_pos_by_dir"] = p5.groupby("dirn").apply(tday)
    # outside regime: wide days elsewhere h=2
    o = d[(~d.reg) & (d.h == 2) & d.rx.notna()]
    o = o.assign(wide=o.rx > 0)
    out["h2_outside_regime_wide"] = o.groupby(["trend", "agit", "wide"]).apply(tday)
    return out
