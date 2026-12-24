"""Dig 2, fifteenth look. After goon.py.   VENV_PYTHON calm/others.py fetch|fact|btc   -> calm/tables/others_*.csv
Written before looking.
WHICH COINS: the 40 most traded pairs on Binance spot in December 2021 (scales/at_the_time.py's panel, so chosen as of then, dead ones kept) that are not ours, nor the 4 final coins, nor dollars; their dollar perpetuals, hourly, 2021-11 to 2026-08 (data.binance.vision, free), to their last day.
FACT: "an agitated coin that is up over 30 days goes on rising, a calm one does not" (look8, look9) on those coins in 2022-26, the years never read on them. Midnight to midnight, an hour late, by state among coins up over 30 days; bps a day, errors from weeks, by year; and LESS the day's average of all coins of the group (what is the coin's own and not the market's).
 HOLDS if agitated less calm is above 0 by 2 errors. The weeks are the same as ours, so this judges the choice of coins, not of years.
BTC: seen in goon.py, not judged: in hot rises of 2022-26, coins that lagged bitcoin over 30 days go on (+0.22, 4.0 errors at 5 days, 5 years of 5), 2018-21 +0.03 (0.5). It is a figure of the whole market: other coins cannot judge it, other days and years can. So, for the average of our coins, next 1, 5 days: link with (bitcoin's 30-day move less the average coin's), on hot days (a quarter of the coins hot or more), other days, all days, each year 2018-26, and by fifth in bps.
 It becomes a fact of the market only if all days show it with 2 errors in both periods. Expected: no; true in 2022-26 only."""
import sys, io, time, zipfile, urllib.request, urllib.error, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import look1 as L, fast
from look1 import T, HERE, YS, N
from look4 import save
from look5 import ratio
D = Path.home() / "perp_15m/others"; MS = [str(m) for m in pd.period_range("2021-11", "2026-08", freq="M")]
def names():
    sys.path.insert(0, str(HERE.parent / "scales")); import at_the_time as AT; px = AT.merged("1h"); v = px["value"].loc["2021-12"].sum().drop(px["ours"]); bad = {"ICP", "CVX", "QNT", "MANA"}; v = v[[c for c in v.index if not any(str(c).replace("USDT", "") == b for b in bad) and c not in bad]]; return list(v.sort_values(ascending=False).index[:40])
def month(a):
    c, m = a
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/klines/{c}/1h/{c}-1h-{m}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); return pd.Series(d[4].to_numpy(), pd.to_datetime(d[0].astype("int64"), unit="ms"))
def fetch():
    n = names(); print(n); s = lambda c: str(c) if str(c).endswith("USDT") else f"{c}USDT"; al = {"SHIBUSDT": "1000SHIBUSDT", "XECUSDT": "1000XECUSDT"}
    with ThreadPoolExecutor(32) as ex: got = list(ex.map(month, [(al.get(s(c), s(c)), m) for c in n for m in MS]))
    o = {}
    for i, c in enumerate(n):
        k = [x for x in got[i * len(MS):(i + 1) * len(MS)] if x is not None]
        if k: o[s(c)[:-4]] = pd.concat(k).pipe(lambda x: x[~x.index.duplicated()])
    H = pd.DataFrame(o).sort_index(); H.to_pickle(D.with_suffix(".pkl")); print("with a perpetual", H.shape, "| ended before 2026-08:", {c: str(H[c].last_valid_index().date()) for c in H if H[c].last_valid_index() < pd.Timestamp("2026-08-30")})
def fact():
    R = []; Hs = {"others, 2022-26": pd.read_pickle(D.with_suffix(".pkl")), "ours, 2022-26": L.closes()[lambda c: c.index.minute == 45].pipe(lambda h: h.set_axis(h.index - pd.Timedelta("45min")))}
    for g, H in Hs.items():
        H = H.asfreq("h"); S, _ = L.states(H); k = H.index.hour == 23; S, up = S[k], (H / H.shift(720) > 1)[k]; x = 1e4 * (H.shift(-25) / H.shift(-1) - 1)[k]; x = x.where(x.abs() < 2e4)["2022":"2026-08-29"]; S, up = S.reindex(x.index), up.reindex(x.index); own = x.sub(x.mean(axis=1), axis=0); w = x.index.to_period("W")
        for lab, y in (("whole", x), ("less the day's average coin", own)):
            c = {j: y.where((S == j) & up) for j in range(3)}; f = lambda z: ratio(z.sum(axis=1), z.notna().sum(axis=1), w)
            for j in range(3): u, e = f(c[j]); R.append({"coins": g, "move": lab, "up 30 days and": N[j], "coin-days": int(c[j].notna().sum().sum()), "bps a day (errors)": f"{u:.0f} ({u / e:+.1f})", **{str(q): round(float(c[j].loc[str(q)].stack().mean())) for q in YS}})
            d = []; a, b = c[2], c[0]; ua, ub = f(a)[0], f(b)[0]; na, nb = a.notna().sum().sum(), b.notna().sum().sum(); z = ((a - ua).sum(axis=1) / na - (b - ub).sum(axis=1) / nb).groupby(w).sum(); e = float((z ** 2).sum() ** .5); R.append({"coins": g, "move": lab, "up 30 days and": "agitated less calm", "bps a day (errors)": f"{ua - ub:.0f} ({(ua - ub) / e:+.1f})", **{str(q): round(float(a.loc[str(q)].stack().mean() - b.loc[str(q)].stack().mean())) for q in YS}})
    save(R, "others_fact")
def btc():
    import goon; R = []; F = []
    for g in ("2018-21", "2022-26"):
        H, V, M, (a, b) = goon.prices(g); r = H.pct_change(fill_method=None); r = r.where(r.abs() < 1.5); am = np.log1p(r.mean(axis=1)).cumsum(); k = H.index.hour == 23; ab = r.abs(); q = ab.rolling(24, min_periods=20).mean() / ab.rolling(720, min_periods=600).mean(); hot = (q.gt(L.limits(q, .8), axis=0) & (H / H.shift(720) > 1)).where(q.notna()).astype(float).mean(axis=1)[k]; s = (np.log(H.BTC) - np.log(H.BTC).shift(720) - am + am.shift(720))[k]; vol = r.mean(axis=1).rolling(720).std()[k]
        for n in (1, 5):
            y = (am.shift(-24 * n - 1) - am.shift(-1))[k]; d = pd.DataFrame({"s": s, "y": y / vol / (24 * n) ** .5, "b": 1e4 * y, "hot": hot})[a:b].dropna()
            for lab, z in (("hot days", d[d.hot >= .25]), ("other days", d[d.hot < .25]), ("all days", d)):
                def lk(t): rk = lambda v: (v.rank(pct=True) - .5) * 12 ** .5; u, e = ratio(rk(t.s) * rk(t.y), pd.Series(1., t.index), t.index.to_period("M")); return f"{u:+.2f} ({u / e:+.1f})"
                R.append({"years": g, "days": lab, "next": f"{n} d", "number": len(z), "link (errors, months)": lk(z), **{str(j): lk(t) for j, t in z.groupby(z.index.year) if len(t) > 25}})
                c = pd.qcut(z.s, 5, labels=False); F.append({"years": g, "days": lab, "next": f"{n} d", **{f"fifth {i + 1}, bps": round(float(z.b[c == i].mean())) for i in range(5)}})
    save(R, "others_btc"); save(F, "others_btc_fifths")
if __name__ == "__main__": pd.set_option("display.width", 260); globals()[sys.argv[1]]()
