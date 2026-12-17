import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 6, 12]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.append(c[idx + h] / c[idx] - 1)
            rs = np.concatenate(rs)
            drift[(coin, h)] = (np.nanmean(rs), np.nanstd(rs))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi, lo, cl, vol = b["high"], b["low"], b["close"], b["volume"]
            ph = hi.shift(1).rolling(6).max()
            pl = lo.shift(1).rolling(6).min()
            vr = vol / vol.shift(1).rolling(30).mean()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            n = len(b)
            # beyond: signed distance of close past the level (positive = closed beyond)
            for typ, mask, pierce, beyond, sgn in [
                ("up_reclaim", (hi > ph) & (cl < ph), hi / ph - 1, cl / ph - 1, -1),
                ("up_break", (hi > ph) & (cl >= ph), hi / ph - 1, cl / ph - 1, -1),
                ("dn_reclaim", (lo < pl) & (cl > pl), 1 - lo / pl, 1 - cl / pl, 1),
                ("dn_break", (lo < pl) & (cl <= pl), 1 - lo / pl, 1 - cl / pl, 1),
            ]:
                ev = np.where(mask.fillna(False).values)[0]
                for h in H:
                    seen = set()
                    d, s = drift[(coin, h)]
                    for i in ev:
                        cell = i // h
                        if cell in seen or i + h >= n:
                            continue
                        seen.add(cell)
                        r = cl.iloc[i + h] / cl.iloc[i] - 1
                        rows.append(dict(coin=coin, typ=typ, h=h, day=day.iloc[i],
                                         rev=sgn * (r - d), strength=sgn * (r - d) / s,
                                         pierce=pierce.iloc[i] / s, beyond=beyond.iloc[i] / s,
                                         vr=vr.iloc[i], trend=b["regime_trend"].iloc[i],
                                         agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["vr"])

    def summ(g):
        x = g["rev"].values
        m = x.mean()
        ds = pd.Series(x - m).groupby(g["day"].values).sum()
        D = len(ds)
        se = np.sqrt((ds ** 2).sum()) / len(x) * np.sqrt(D / max(D - 1, 1))
        return pd.Series(dict(n=len(x), days=D, rev_bps=m * 1e4, t=m / se if se > 0 else np.nan,
                              strength=g["strength"].mean()))

    out = {}
    # graded: spearman of rev with pierce, beyond, log volume ratio
    cr = []
    for (typ, h), g in df.groupby(["typ", "h"]):
        rec = dict(typ=typ, h=h, n=len(g))
        for v in ["pierce", "beyond", "vr"]:
            rho, p = stats.spearmanr(g[v], g["rev"])
            rec[v + "_rho"] = rho
            rec[v + "_z"] = rho * np.sqrt(len(g))
        cr.append(rec)
    out["spearman of move-toward-range with pierce, close-beyond, volume"] = pd.DataFrame(cr).set_index(["typ", "h"])
    df["vq"] = df.groupby(["typ", "h"])["vr"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["up_reclaim by volume quintile and horizon"] = df[df.typ == "up_reclaim"].groupby(["h", "vq"]).apply(summ)
    out["up_break by volume quintile and horizon"] = df[df.typ == "up_break"].groupby(["h", "vq"]).apply(summ)
    out["dn_reclaim by trend and horizon"] = df[df.typ == "dn_reclaim"].groupby(["trend", "h"]).apply(summ)
    hv = df[(df.vq >= 3) & df.typ.isin(["up_reclaim", "up_break"])]
    out["up sweeps, top-2 volume quintiles, by trend, h3"] = hv[hv.h == 3].groupby(["typ", "trend"]).apply(summ)
    return out
