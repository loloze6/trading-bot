def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            hi, lo, cl, op, vol = [df[k].astype(float) for k in ["high", "low", "close", "open", "volume"]]
            prior_hi = hi.shift(1).rolling(20).max()
            newhigh = hi > prior_hi
            rng = (hi - lo).replace(0, np.nan)
            loc = (cl - lo) / rng
            ret = cl.pct_change()
            sd = ret.rolling(20).std() * cl.shift(1)
            shadow = (hi - np.maximum(cl, op)) / sd
            vr = vol / vol.shift(1).rolling(20).mean()
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            n = len(df)
            for h in H:
                for start in range(0, n, h):
                    end = min(start + h, n)
                    for kind in ["rej", "nonrej", "all_ra"]:
                        for t in range(start, end):
                            if not ra.iloc[t]:
                                continue
                            if kind == "rej" and not (newhigh.iloc[t] and loc.iloc[t] < 0.5):
                                continue
                            if kind == "nonrej" and not (newhigh.iloc[t] and loc.iloc[t] >= 0.5):
                                continue
                            if t + h >= n:
                                break
                            r = cl.iloc[t + h] / cl.iloc[t] - 1
                            rows.append(dict(coin=coin, w=w, h=h, kind=kind, day=day.iloc[t],
                                             year=day.iloc[t].year, r=r, adj=r - drift[(coin, h)],
                                             strength=(r - drift[(coin, h)]) / usual[(coin, h)],
                                             vr=vr.iloc[t], shadow=shadow.iloc[t], loc=loc.iloc[t]))
                            break
    d = pd.DataFrame(rows)

    def summ(g):
        s = g.groupby("day")["adj"].sum()
        nd = len(s)
        m = g["adj"].mean()
        se = np.sqrt((s - s.mean()).pow(2).sum() * nd / (nd - 1)) / len(g) if nd > 1 else np.nan
        return pd.Series(dict(n=len(g), days=nd, mean_adj=m, t=m / se if se else np.nan,
                              mean_raw=g["r"].mean(), strength=g["strength"].mean()))
    out = {}
    out["by_kind_h"] = d.groupby(["kind", "h"]).apply(summ)
    rj = d[(d.kind == "rej")]
    out["rej_by_coin_h3"] = rj[rj.h == 3].groupby("coin").apply(summ)
    out["rej_by_year_h3"] = rj[rj.h == 3].groupby("year").apply(summ)
    for col in ["vr", "shadow", "loc"]:
        x = rj.dropna(subset=[col]).copy()
        x["q"] = x.groupby("h")[col].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
        out[f"rej_{col}_tercile"] = x.groupby(["h", "q"]).apply(summ)
    nr = d[(d.kind == "nonrej") & (d.h == 3)].groupby("coin").apply(summ)
    out["nonrej_by_coin_h3"] = nr
    return out
