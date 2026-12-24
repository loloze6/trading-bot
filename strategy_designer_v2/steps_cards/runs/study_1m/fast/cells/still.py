"""Dig 3, second question, last step: a fall STILL shared hours after its start; open contracts; a price that can be had. Written before its figures (2026-12-24). Observation, to 2026-08-31.
  VENV_PYTHON -W ignore cells/still.py fetch | run     -> tables/still.json      (after shared.py; fetch: Kraken's mark by the hour, by the minute at each start, Binance's open contracts; outside git)
SEEN BEFORE (votes.py, one vote an hour, our 25, 2022-26): hours over 12 h after the start of a fall that is still shared are followed by more than its first hours. An hour's vote misled me once: here ONE VOTE A FALL.
1 STILL SHARED: bought at the first hour whose share is again 2 in 3 or more, at least 6, 12, 24, 48 hours after the start (known at that hour); next 24 and 72 hours; to 2021 and from 2022, and by year for 12 hours. Beside it: all
  falls bought blindly at the same hours after the start, whether still shared or not; and how many bps lower than the start. 4 delays x 2 horizons = 8 readings, all shown.
2 OPEN CONTRACTS, falls from 2021-12: change of the open contracts (in coins) of our 25 over the 24 hours before the start, their middle value (positions/fetch_metrics.py's source: a row counts 10 minutes after its stamp). Cut at its
  middle, next 24 and 72 hours: 2 more readings beside shared.py's 24.
3 KRAKEN'S MARK, from 2022-04: our 25 coins listed there, equal money, bought at the mark ONE MINUTE after the hour's close, sold at the mark's hourly close 4, 24, 72 hours later, less each coin's own cost in and out; beside the
  same coins on Binance at the hour's close. For the start, and for the falls still shared at 12 hours.
4 THE TWO FACTORS of what is bought at the start and at 12 hours: net a dollar, accounts traded a day, % a day.
EXPECTED: still shared at 12 h: above the start since 2022, not to 2021; open contracts: more closed, better bounce, within luck; Kraken within 20 bps of Binance; under 0.05 % of the account a day.
Why this can't leak: starts, shares and open contracts are known at the hour; every gain starts after it."""
import io, json, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, shared as s
from shared import CACHE, T, FIRST, LAST, fast
def get(u, miss=None):
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return miss
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    raise err
def mark(c, a, z, bar):
    b = get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{'XBT' if c == 'BTC' else c}USD/{bar}?from={a}&to={z}"); d = pd.DataFrame(json.loads(b)["candles"] if b else []); return d.close.astype(float).set_axis(pd.to_datetime(d.time, unit="ms")) if len(d) else None
def moments():
    """start of each fall, and the first hour still shared at least w hours after it"""
    C, V, M, F, m, idx, share = s.build(); sh = share[FIRST:LAST]; off = share.index.get_loc(sh.index[0]); st, hot = s.starts(sh, 2 / 3); st, hot = [i + off for i in st], hot + off; e = st[1:] + [len(share)]; return F, idx, share, st, {w: [next((int(h) for h in hot if h >= i + w and h < z), None) for i, z in zip(st, e)] for w in (6, 12, 24, 48)}
def fetch():
    F, idx, share, st, W = moments(); ep = lambda t: int(t.timestamp()); T1 = lambda i: share.index[i] + pd.Timedelta("1h"); A, Z = ep(pd.Timestamp("2022-03-22")), ep(pd.Timestamp("2026-09-01")); H = {}
    def coin(c): r = [mark(c, a, min(a + 1500 * 3600, Z) - 1, "1h") for a in range(A, Z, 1500 * 3600)]; r = [x for x in r if x is not None]; return c, pd.concat(r).sort_index() if r else None
    with ThreadPoolExecutor(5) as ex: H = {c: x[~x.index.duplicated()] for c, x in ex.map(coin, fast.COINS) if x is not None}
    H = pd.DataFrame(H).asfreq("h"); assert H.index[-1] < pd.Timestamp("2026-09-01"); B = sorted({T1(i) for i in [*st, *[q for q in W[12] if q]] if T1(i) >= pd.Timestamp("2022-04-01")}); J = [(c, t) for t in B for c in H if H[c][:t].notna().sum() > 24]
    with ThreadPoolExecutor(5) as ex: Q = list(ex.map(lambda j: (*j, mark(j[0], ep(j[1]), ep(j[1]) + 119, "1m")), J))
    near = {(c, t): float(x.iloc[0]) for c, t, x in Q if x is not None and len(x) and x.index[0] - t < pd.Timedelta("2min")}      # the close of the first minute after the hour: the mark one minute later
    def day(j):
        c, d = j; b = get(f"https://data.binance.vision/data/futures/um/daily/metrics/{'1000PEPE' if c == 'PEPE' else c}USDT/{'1000PEPE' if c == 'PEPE' else c}USDT-metrics-{d:%Y-%m-%d}.zip")
        if b is None: return c, None
        z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0])); return c, pd.to_numeric(x.sum_open_interest, errors="coerce").set_axis(pd.to_datetime(x.create_time))
    days = sorted({(T1(i).normalize() - pd.Timedelta(days=k)) for i in st if T1(i) >= pd.Timestamp("2021-12-03") for k in (0, 1, 2)})
    with ThreadPoolExecutor(24) as ex: O = list(ex.map(day, [(c, d) for c in fast.COINS for d in days]))
    P = {}; [P.setdefault(c, []).append(x) for c, x in O if x is not None]; P = {c: (lambda q: q[~q.index.duplicated()])(pd.concat(x).sort_index()) for c, x in P.items()}; pd.to_pickle({"hours": H, "minute": near, "open": P}, CACHE / "still.pkl"); print("mark", H.shape, "| minutes", len(near), "of", len(J), "| open contracts", len(P), "coins", flush=True)
def run():
    F, idx, share, st, W = moments(); P = idx.to_numpy(); n = len(P); y = share.index.year; X = pd.read_pickle(CACHE / "still.pkl"); R = {}; aft = lambda i, h: P[i + h] / P[i] - 1
    def two(I, h): I = [i for i in I if i is not None and i + h < n]; v = np.array([aft(i, h) for i in I]); o = np.array([y[i] <= 2021 for i in I]); return {"to 2021": s.pair(v[o]), "from 2022": s.pair(v[~o]), "all": s.pair(v)}
    for w, I in W.items():
        for h in (24, 72): R[f"1 still shared at least {w} h after the start: next {h} h"] = two(I, h) | {"all falls, blindly at the same hours after": two([i + (q - i if q else w) for i, q in zip(st, I)], h)}
        R[f"1 at {w} h: price against the start, bps"] = s.pair(np.array([P[q] / P[i] - 1 for i, q in zip(st, I) if q]))
    R["1 still shared at 12 h, next 24 h, by year"] = {int(k): s.pair(np.array([aft(q, 24) for q in W[12] if q and y[q] == k and q + 24 < n])) for k in sorted(set(y[[q for q in W[12] if q]]))}
    T1 = lambda i: share.index[i] + pd.Timedelta("1h"); oi = []
    for i in st:
        t = T1(i) - pd.Timedelta("10min"); v = []
        for c, x in X["open"].items():
            a, b = x[:t].tail(1), x[:t - pd.Timedelta("24h")].tail(1)
            if len(a) and len(b) and t - a.index[0] < pd.Timedelta("70min") and t - pd.Timedelta("24h") - b.index[0] < pd.Timedelta("70min") and b.iloc[0] > 0: v.append(a.iloc[0] / b.iloc[0] - 1)
        oi.append(np.median(v) if len(v) >= 5 else np.nan)
    oi = np.array(oi); ok = np.isfinite(oi); q = np.nanmedian(oi); R["2 open contracts, change in 24 h before the start: falls, middle %"] = [int(ok.sum()), round(100 * float(q), 1)]
    for h in (24, 72): a, b = (np.array([aft(i, h) for i, u in zip(st, oi) if np.isfinite(u) and (u < q) == k and i + h < n]) for k in (True, False)); R[f"2 next {h} h: more closed; less closed; gap and error"] = [s.pair(a), s.pair(b), [round(1e4 * float(a.mean() - b.mean())), round(1e4 * float((s.se(a) ** 2 + s.se(b) ** 2) ** .5))]]
    H = X["hours"]; ours = pd.read_pickle(CACHE / "spot.pkl")["close"]; K = pd.read_csv(s.FAST / "spread/by_coin.csv", index_col=0); K = pd.DataFrame({k: pd.to_numeric(K[str(k)].astype(str).str.split("±").str[0].str.strip(), errors="coerce") for k in range(2022, 2027)}).bfill(axis=1).ffill(axis=1) * 1e-4
    for n_, I in (("start", st), ("still shared at 12 h", W[12])):
        for h in (4, 24, 72):
            A, B, N = [], [], []
            for i in I:
                if i is None or T1(i) < pd.Timestamp("2022-04-01"): continue
                t = T1(i); co = [c for c in H if (c, t) in X["minute"] and t + pd.Timedelta(hours=h - 1) in H.index and np.isfinite(H.at[t + pd.Timedelta(hours=h - 1), c]) and c in ours and np.isfinite(ours.at[share.index[i], c]) and share.index[i] + pd.Timedelta(hours=h) in ours.index and np.isfinite(ours.at[share.index[i] + pd.Timedelta(hours=h), c])]
                if len(co) < 5: continue
                g = np.array([H.at[t + pd.Timedelta(hours=h - 1), c] / X["minute"][c, t] - 1 for c in co]); A.append(g.mean()); N.append((g - 2 * K.loc[co, t.year].to_numpy()).mean()); B.append(np.mean([ours.at[share.index[i] + pd.Timedelta(hours=h), c] / ours.at[share.index[i], c] - 1 for c in co]))
            R[f"3 {n_}, {h} h, from 2022-04: Kraken's mark a minute later; net of cost; Binance at the hour"] = [s.pair(np.array(v)) for v in (A, N, B)]
            if h == 24 and len(N): D = (pd.Timestamp(LAST) - pd.Timestamp("2022-04-01")).days; R[f"4 {n_}, held 24 h: net bps a dollar traded, accounts traded a day, % a day"] = [round(1e4 * float(np.mean(N)) / 2, 1), round(2 * len(N) / D, 3), round(100 * float(np.sum(N)) / D, 3)]
    (T / "still.json").write_text(json.dumps(R, indent=1) + "\n"); [print(k, v) for k, v in R.items()]
if __name__ == "__main__": fetch() if sys.argv[1] == "fetch" else run()
