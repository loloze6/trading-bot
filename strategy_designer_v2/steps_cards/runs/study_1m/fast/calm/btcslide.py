"""Check of others.py btc, written after its table was seen and before this result: how often does chance give it?   VENV_PYTHON calm/btcslide.py   -> calm/tables/others_btc_slide.json
Hot days (a quarter of our coins agitated and up over 30 days), 2022-26, next 5 days of the average coin, against bitcoin's 30-day move less the average coin's. The signal is slid in time by a random 60 days or more (1,000 times), the hot days kept: share of slides with a link as high; and with as many years of the same sign. Because 14 things x 2 horizons x 2 readings were looked at (56), the share is to be under 0.1 of 100 to stand after that count.
Also: how many separate hot stretches (5 days apart) and weeks; the mean of stretches with bitcoin ahead against behind, one figure a stretch, from its first hot day."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L, goon
from look1 import T
R = {}; rng = np.random.default_rng(5)
for g in ("2022-26", "2018-21"):
    H, V, M, (a, b) = goon.prices(g); r = H.pct_change(fill_method=None); r = r.where(r.abs() < 1.5); am = np.log1p(r.mean(axis=1)).cumsum(); k = H.index.hour == 23; ab = r.abs(); q = ab.rolling(24, min_periods=20).mean() / ab.rolling(720, min_periods=600).mean(); hot = (q.gt(L.limits(q, .8), axis=0) & (H / H.shift(720) > 1)).where(q.notna()).astype(float).mean(axis=1)[k]; s = (np.log(H.BTC) - np.log(H.BTC).shift(720) - am + am.shift(720))[k]; y = (am.shift(-121) - am.shift(-1))[k]; vol = r.mean(axis=1).rolling(720).std()[k]
    d = pd.DataFrame({"s": s, "y": y / vol, "b": 1e4 * y, "h": hot >= .25})[a:b].dropna(); h = d.h.to_numpy(bool); x = d.s.to_numpy(); yy = d.y[h].rank().to_numpy(); lk = lambda z: float(np.corrcoef(pd.Series(z[h]).rank(), yy)[0, 1]); seen = lk(x); sl = [lk(np.roll(x, int(rng.integers(60, len(x) - 60)))) for _ in range(1000)]
    t = d.index[h]; new = np.r_[True, np.diff(t) > np.timedelta64(5, "D")]; f = d.loc[t[new]]; up = f.s > f.s.median(); R[g] = {"hot days": int(h.sum()), "weeks": int(t.to_period("W").nunique()), "stretches": int(new.sum()), "link seen": round(seen, 2), "slides as high, of 100": round(100 * float(np.mean(np.array(sl) >= seen)), 1), "slides 95th, 99th": [round(float(np.quantile(sl, v)), 2) for v in (.95, .99)], "stretches, next 5 days bps: bitcoin ahead, number, up": [round(f.b[up].mean()), int(up.sum()), int((f.b[up] > 0).sum())], "bitcoin behind": [round(f.b[~up].mean()), int((~up).sum()), int((f.b[~up] > 0).sum())], "link of first days": round(float(f.s.corr(f.y, method="spearman")), 2)}
for a, v in R.items(): print(a, v)
(T / "others_btc_slide.json").write_text(json.dumps(R, indent=1) + "\n")
# by year (added after the result above): does who led explain which years failed?
Y = []
for g in ("2022-26", "2018-21"):
    H, V, M, (a, b) = goon.prices(g); r = H.pct_change(fill_method=None); r = r.where(r.abs() < 1.5); am = np.log1p(r.mean(axis=1)).cumsum(); k = H.index.hour == 23; ab = r.abs(); q = ab.rolling(24, min_periods=20).mean() / ab.rolling(720, min_periods=600).mean(); hot = (q.gt(L.limits(q, .8), axis=0) & (H / H.shift(720) > 1)).where(q.notna()).astype(float).mean(axis=1)[k]; s = (np.log(H.BTC) - np.log(H.BTC).shift(720) - am + am.shift(720))[k]; d = pd.DataFrame({"s": s, "b": 1e4 * (am.shift(-121) - am.shift(-1))[k], "h": hot >= .25})[a:b].dropna(); t = d.index[d.h]; f = d.loc[t[np.r_[True, np.diff(t) > np.timedelta64(5, "D")]]]; mid = f.s.median()
    for y, z in f.groupby(f.index.year): u = z.s > mid; Y.append({"year": y, "hot stretches": len(z), "bitcoin ahead": int(u.sum()), "ahead: next 5 days bps, up": f"{z.b[u].mean():.0f}, {int((z.b[u] > 0).sum())}", "behind: number, bps, up": f"{int((~u).sum())}, {z.b[~u].mean():.0f}, {int((z.b[~u] > 0).sum())}", "middle lead, points": round(100 * z.s.median(), 1), "all": round(z.b.mean())})
Y = pd.DataFrame(Y); Y.to_csv(T / "others_btc_years.csv", index=False); print(Y.to_string())
