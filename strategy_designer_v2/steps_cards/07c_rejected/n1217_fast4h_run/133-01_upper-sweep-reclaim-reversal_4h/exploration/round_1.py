import numpy as np
import pandas as pd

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
            rs = np.concatenate(rs) if rs else np.array([])
            drift[(coin, h)] = (np.nanmean(rs), np.nanstd(rs))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi, lo, cl, op, vol = b["high"], b["low"], b["close"], b["open"], b["volume"]
            ph = hi.shift(1).rolling(6).max()
            pl = lo.shift(1).rolling(6).min()
            vr = vol / vol.shift(1).rolling(30).mean()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            n = len(b)
            for typ, mask, pierce, cdep, sgn in [
                ("up_reclaim", (hi > ph) & (cl < ph), hi / ph - 1, 1 - cl / ph, -1),
                ("up_break", (hi > ph) & (cl >= ph), hi / ph - 1, 1 - cl / ph, -1),
                ("dn_reclaim", (lo < pl) & (cl > pl), 1 - lo / pl, cl / pl - 1, 1),
                ("dn_break", (lo < pl) & (cl <= pl), 1 - lo / pl, cl / pl - 1, 1),
            ]:
                ev = np.where(mask.fillna(False).values)[0]
                for h in H:
                    seen = set()
                    for i in ev:
                        cell = i // h
                        if cell in seen or i + h >= n:
                            continue
                        seen.add(cell)
                        r = cl.iloc[i + h] / cl.iloc[i] - 1
                        d, s = drift[(coin, h)]
                        rows.append(dict(coin=coin, win=w, typ=typ, h=h, day=day.iloc[i],
                                         rev=sgn * (r - d), tot=sgn * r, strength=sgn * (r - d) / s,
                                         pierce=pierce.iloc[i], cdep=cdep.iloc[i], vr=vr.iloc[i],
                                         trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                         year=day.iloc[i].year))
    df = pd.DataFrame(rows)

    def summ(g):
        x = g["rev"].values
        m = x.mean()
        ds = pd.Series(x - m).groupby(g["day"].values).sum()
        D = len(ds)
        se = np.sqrt((ds ** 2).sum()) / len(x) * np.sqrt(D / max(D - 1, 1))
        return pd.Series(dict(n=len(x), days=D, rev_bps=m * 1e4, t=m / se if se > 0 else np.nan,
                              tot_bps=g["tot"].mean() * 1e4, strength=g["strength"].mean()))

    out = {}
    out["by type and horizon (rev = toward range)"] = df.groupby(["typ", "h"]).apply(summ)
    d3 = df[df.h == 3].copy()
    d3["pierce_q"] = d3.groupby("typ")["pierce"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    d3["cdep_q"] = d3.groupby("typ")["cdep"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    d3["vr_q"] = d3.groupby("typ")["vr"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    rec = d3[d3.typ.isin(["up_reclaim", "dn_reclaim"])]
    out["reclaim h3 by pierce tercile"] = rec.groupby(["typ", "pierce_q"]).apply(summ)
    out["reclaim h3 by close-back tercile"] = rec.groupby(["typ", "cdep_q"]).apply(summ)
    out["reclaim h3 by volume tercile"] = rec.groupby(["typ", "vr_q"]).apply(summ)
    out["reclaim h3 by trend"] = rec.groupby(["typ", "trend"]).apply(summ)
    out["reclaim h3 by agitation"] = rec.groupby(["typ", "agit"]).apply(summ)
    out["up_reclaim h3 by coin"] = d3[d3.typ == "up_reclaim"].groupby("coin").apply(summ)
    out["up_reclaim h3 by year"] = d3[d3.typ == "up_reclaim"].groupby("year").apply(summ)
    return out
