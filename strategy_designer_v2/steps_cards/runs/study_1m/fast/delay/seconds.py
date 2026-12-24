"""Direction 13, the first minute second by second.   DELAY_CACHE=DIR VENV_PYTHON -W ignore delay/seconds.py
Why: bot.py finds that the 4-hour strategies' orders that open or add lose 4 to 9 bps in the first minute, and nothing much after. The live bot's orders leave 16 to 28 seconds after the hour. How much is gone by then?
Written before the result (2026-12-24). A measure, 0 variant.
- 700 orders that open or add, of the 4-hour strategies netted, drawn with a chance in proportion to their size (seed 13), in each period (2018-09 to 2021, 2022 to 2024); and 400 of the daily ones beside.
- Binance's record of every spot trade of that coin (public archive). Price after s seconds = the first trade at or after the close + s, for s = 0, 1, 2, 5, 10, 20, 30, 60; reference = the LAST trade before the close
  (what the decision knew). An average weighted by nothing more (the draw already is by size); t over days.
- TRAP: the last trade before the close is on the buyers' or sellers' side at random, but a signal that buys after a rise may see it on the buyers' side. So also: reference = the average of the last hurried buy and the
  last hurried sell before the close (the middle), and after: the middle again (last buy and last sell known at s). That is the true move of the price, without the spread.
- READING: what can be won by sending sooner = the middle's move from 2 seconds to 20 seconds. Worth telling the operator if over 1.5 bps with t 3 in both periods.
EXPECTED: most of it is gone in 5 seconds: nothing to win.
Why this can't leak: an execution measure on finished trades; nothing is chosen."""
import bot as b
from bot import *
import io, zipfile
from concurrent.futures import ThreadPoolExecutor
S = [0, 1, 2, 5, 10, 20, 30, 60]
def day(c, d):
    u = F.get(f"https://data.binance.vision/data/spot/daily/aggTrades/{c}USDT/{c}USDT-aggTrades-{d}.zip")
    if u is None: return None
    z = zipfile.ZipFile(io.BytesIO(u)); out = []
    for x in pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[1, 5, 6], chunksize=2_000_000, dtype=str):
        x = x[x[5].str.isdigit()]; t = x[5].astype("int64").to_numpy(); t = np.where(t > 1e14, t // 1000, t); out.append((x[1].astype(float).to_numpy(), t, x[6].str.lower().ne("true").to_numpy(), ))
    return [np.concatenate(k) for k in zip(*out)]
def one(j):
    c, m, w = j; t = F.START + pd.Timedelta(minutes=int(m)); a = t.value // 10**6; L = []
    try:
        for d in sorted({str((t - pd.Timedelta("1ms")).date()), str(t.date())}):
            x = day(c, d)
            if x is not None: k = (x[1] >= a - 600_000) & (x[1] <= a + 180_000); L.append([v[k] for v in x])
    except Exception as e: return {"bad": str(e)[:60]}
    if not L: return {"bad": "no file"}
    p, s, buy = (np.concatenate(v) for v in zip(*L)); n = np.searchsorted(s, a); o = {"day": t.normalize(), "coin": c}
    if n == 0: return {"bad": "no trade in 10 minutes"}
    def mid(k):
        B, A = np.flatnonzero(buy[:k]), np.flatnonzero(~buy[:k]); return (p[B[-1]] + p[A[-1]]) / 2 if len(B) and len(A) else np.nan
    m0 = mid(n); o["spread"] = 0.
    for q in S:
        i = np.searchsorted(s, a + q * 1000); o[f"trade {q}"] = w * (p[min(i, len(p) - 1)] / p[n - 1] - 1) * 1e4; o[f"middle {q}"] = w * (mid(max(i, n)) / m0 - 1) * 1e4
    return o
if __name__ == "__main__":
    B, _ = books(); out = {}
    for lab, k in (("4h", 700), ("1d", 400)):
        x = rows(B[lab]); x = x[(x.o * (x.p - x.o) >= 0) & (x.o.abs() > 1e-9)]; y = x.day.dt.year
        for n, a, z in (("2018-09 to 2021", 2018, 2021), ("2022 to 2024", 2022, 2024)):
            q = x[(y >= a) & (y <= z)]; q = q.iloc[np.random.default_rng(13).choice(len(q), k, replace=False, p=(q.o.abs() / q.o.abs().sum()).to_numpy())]
            with ThreadPoolExecutor(10) as ex: R = pd.DataFrame(list(ex.map(one, zip(q.coin, q.m, np.sign(q.o)))))
            bad = int(R.bad.notna().sum()) if "bad" in R else 0; R = R[R.day.notna()]
            def s(v):
                e = (v - v.mean()).groupby(R.day).sum(); return round(float(v.mean()), 2), round(float(v.mean() / ((e ** 2).sum() ** .5 / len(v))), 1)
            r = {"orders": len(R), "left out": bad, **{w: {str(c): s(R[f"{w} {c}"].fillna(0)) for c in S} for w in ("trade", "middle")}, "middle, from 2 to 20 seconds": s((R["middle 20"] - R["middle 2"]).fillna(0)), "middle, from 20 to 60 seconds": s((R["middle 60"] - R["middle 20"]).fillna(0))}; out[f"{lab} {n}"] = r; print(lab, n, json.dumps(r), flush=True)
    (HERE / "seconds.json").write_text(json.dumps(out, indent=1) + "\n")
