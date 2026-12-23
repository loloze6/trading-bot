"""Size, third question: is "after a calm, breaks go on" (states.py) true where it was not found? Same rule, unchanged, on other coins and on earlier years.
  VENV_PYTHON elsewhere.py fetch        the other coins' minutes (~/binance_1m/other/, outside git) and who was among the most traded (universe.json)
  VENV_PYTHON elsewhere.py coins|years  -> elsewhere.json
RULES AND BAR, written and committed before any result (the time is the commit's).
- The rule, CALM BREAK: the four A variants of states.py in calm (levels one usual day's move away, or the last 24 hours' extremes; held 24 or 72 hours), a quarter of the money each: no choice between them. On the 25 coins, 2018 to 2021: Sharpe 1.23, t 2.46.
- coins: at each quarter from 2018-01 to 2021-10, the 40 USDT pairs of Binance most traded in the month before, delisted ones included; without our 25, the 4 final coins (never read), dollars and other currencies, and tokens
  with leverage. A coin is bet only in its quarters. The limits of calm stay those of the 25 coins. Beside it the same in agitation and at all times (the 25 showed calm > all > agitated).
- years: the days to 2017-12-31, Kraken spot hours (fast.panel's files; BTC, ETH, LTC, XRP, XMR, ZEC; from their own first 90 days). No minutes there: an hour plays the minute's part, so an order is filled at the worse of
  its level and the NEXT HOUR's open, and an hour that touches both levels loses both. First shown on 2018 to 2021 and the 25 coins on Binance, beside the minutes' figure, to see what hours cost. Limits of calm: the coins' own past, same rule.
- 2 variants (1 rule, 2 places) and the quarter-each mix: 79 so far. **It HOLDS if: coins: t at least 2 after costs and calm better than agitated; years: a gain after costs (Sharpe over 0.5).** Both: the lead is worth a precise version. One: go on
  with doubt. None: it was the best of 76 tries, dropped.
- Expected: other coins t about 1.5 to 2.5 (the days are the same, so they repeat part of the luck); earlier years positive, a wide error (3 years: +/- 0.6).
Why this can't leak: the most traded are read in the month before the quarter; the rest as in states.py."""
import json, re, sys, time, urllib.error
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, pandas as pd
import io, urllib.request, zipfile
import minutes, orders, states, fast
from breaks import limits, HERE, DAYS
OUT = {"ICP", "CVX", "QNT", "MANA", *fast.COINS}; MONEY = set("USDC TUSD PAX USDS USDSB BUSD DAI SUSD UST USDP EUR GBP AUD TRY RUB BRL BIDR BKRW UAH NGN ZAR IDRT PAXG WBTC BTCST USD BTTC".split()); QS = pd.period_range("2018Q1", "2021Q4", freq="Q"); UNI = HERE / "universe.json"; WAYS3 = ("calm", "all", "agitated")
JOBS = {f"{lv} {hold} {s}": states.J[f"{lv} hold {hold}h follow {s}"] for lv in ("swing", "range") for hold in (24, 72) for s in WAYS3}
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: raise
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    raise err
def value(a):
    p, m = a
    try: z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/data/spot/monthly/klines/{p}/1d/{p}-1d-{m}.zip")))
    except urllib.error.HTTPError as e:
        if e.code == 404: return p, m, 0.
        raise
    d = pd.read_csv(z.open(z.namelist()[0]), header=None); return p, m, float(pd.to_numeric(d[7], errors="coerce").sum())
def fetch():
    t, mark = [], ""
    while True:
        x = get(f"https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix=data/spot/monthly/klines/&delimiter=/&marker={mark}").decode(); t += re.findall(r"<Prefix>([^<]+)</Prefix>", x)[1:]
        if "<IsTruncated>true" not in x: break
        mark = re.search(r"<NextMarker>([^<]+)", x)[1]
    P = [q.split("/")[-2] for q in t]; P = [p for p in P if p.endswith("USDT") and p.isascii() and p[:-4] not in OUT | MONEY and not re.search(r"(UP|DOWN|BULL|BEAR)USDT$", p) or p in ("JUPUSDT", "SUPERUSDT")]
    ms = [str((q.start_time - pd.Timedelta("1D")).to_period("M")) for q in QS]
    with ThreadPoolExecutor(24) as ex: V = pd.DataFrame(ex.map(value, [(p, m) for p in P for m in ms]), columns=["p", "m", "v"]).pivot(index="p", columns="m", values="v")
    U = {str(q): sorted(x[:-4] for x in V[m][V[m] > 0].nlargest(40).index) for q, m in zip(QS, ms)}; UNI.write_text(json.dumps(U, indent=0) + "\n"); C = sorted(set(sum(U.values(), []))); print(len(P), "pairs looked at,", len(C), "coins ever among the 40", flush=True)
    fast.COINS[:] = C; (minutes.DIR / "other").mkdir(parents=True, exist_ok=True); minutes.PATH["other"] = "spot"; minutes.fetch("other")
def other(a):
    c, L, U = a; load = minutes.load; minutes.load = lambda x, k="spot", **kw: load(x, "other", **kw); lev = states.levels; mine = [q for q in U if c in U[q]]
    def levels(kind, H, S, at): up, dn, ce = lev(kind, H, S, at); ok = np.isin(at.to_period("Q").astype(str), mine); return np.where(ok, up, np.nan), dn, ce
    states.levels = levels; _, out, live = states.coin((c, JOBS, 0, L)); minutes.load, states.levels = load, lev
    if live is not None: live = live.astype(bool) & np.isin(live.index.to_period("Q").astype(str), mine)
    return c, out, live
def mix(D, s): return sum(D[k] for k in D if k.endswith(s)) / 4
def tell(D, T, a=None):
    o = {}
    for s in WAYS3: d = mix(D, s)[a:]; t = pd.concat([T[k] for k in T if k.endswith(s)]); o[s] = {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2), "trades": len(t), "gross bps": round(1e4 * t.g.mean(), 1), "net bps": round(1e4 * t.net.mean(), 1), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}}; print(s, o[s], flush=True)
    return o
def save(k, v): f = HERE / "elsewhere.json"; r = json.loads(f.read_text()) if f.exists() else {}; r[k] = v; f.write_text(json.dumps(r, indent=1, default=float) + "\n")
def judged(got, live):
    D, T = {}, {}
    for n in JOBS: _, D[n], T[n] = orders.judge({c: o[n] for c, o in got.items() if n in o}, live, n)
    return D, T
def by_hour(P, a, z, L=None):
    """the same rule with an hour in the minute's part; P: hourly open, high, low, close frames"""
    ST = {c: states.state(pd.DataFrame({k: P[k][c] for k in ("high", "low", "close")}).loc[P["close"][c].first_valid_index():]) for c in P["close"]}; R = pd.concat({c: s.ratio for c, s in ST.items()}, axis=1); L = pd.DataFrame({"lo": limits(R, .2), "hi": limits(R, .8)}) if L is None else L; got, live = {}, {}
    for c, S in ST.items():
        H = pd.DataFrame({k: P[k][c] for k in ("open", "high", "low", "close")}).reindex(S.index); at = H.index[(H.index >= a) & (H.index <= z) & (H.index.hour % 4 == 0)]; q = S.ratio.shift(1).reindex(at); lim = L.reindex(at - pd.Timedelta("1h")); o, h, l, cl = (H[k].to_numpy() for k in ("open", "high", "low", "close")); d0 = H.index[0].normalize(); out = {}
        if not q.notna().any(): continue
        for n, j in JOBS.items():
            up, dn, ce = states.levels(j["levels"], H, S, at); s = j["set"]; ok = {"all": q.notna(), "calm": q < lim.lo.to_numpy(), "agitated": q > lim.hi.to_numpy()}[s].to_numpy() & np.isfinite(up) & np.isfinite(dn); i = H.index.get_indexer(at)
            T, _, _ = orders.sim(o, h, l, cl, i, np.where(ok, up, np.nan), dn, ce, j["valid"], j["hold"], 1, 2., 0, 0, 1 + len(o) // 1440 + 2, 0., i * 0); G, K = daily(T, cl, H.index, d0); T = T.copy(); T[:, :2] *= 60; out[n] = (H.index[0], T, G, K, d0)
        got[c] = out; live[c] = S.ratio.notna().resample("D").max()
    return judged(got, pd.DataFrame(live).reindex(pd.date_range(a, z.normalize())).fillna(False).astype(bool))
def daily(T, cl, idx, d0):
    """gain and costs by day of trades on hourly bars, marked at each day's last close (sim's own marks suppose 1440 bars a day)"""
    n = (idx[-1].normalize() - d0).days + 2; G, K = np.zeros(n), np.zeros(n); day = ((idx.normalize() - d0) / pd.Timedelta("1D")).astype(int).to_numpy(); f = pd.Series(cl).ffill().to_numpy()
    for em, xm, side, e, x, *_ in T:
        em, xm = int(em), int(xm); last = e
        for i in range(em, xm):
            if day[i + 1] != day[i]: G[day[i]] += side * (f[i] - last) / e; last = f[i]
        G[day[xm]] += side * (x - last) / e; K[day[em]] += fast.COST; K[day[xm]] += fast.COST * x / e
    return G, K
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "fetch": fetch()
    if w == "coins":
        U = json.loads(UNI.read_text()); L = states.limit(); cs = [c for c in sorted(set(sum(U.values(), []))) if (minutes.DIR / "other" / f"{c}.npz").exists()]
        with ProcessPoolExecutor(4) as ex: got = [g for g in ex.map(other, [(c, L, U) for c in cs]) if g[2] is not None]
        live = pd.DataFrame({c: s for c, _, s in got}).reindex(DAYS).fillna(False).astype(bool); print(len(got), "coins; open a day, mean", round(live.sum(axis=1).mean(), 1)); D, T = judged({c: o for c, o, _ in got}, live); save("other coins, minutes, 2018 to 2021", tell(D, T))
        t = pd.concat([T[k] for k in T if k.endswith("calm")]); g = t.groupby("coin").net.sum(); print("coins up", int((g > 0).sum()), "of", len(g)); mix(D, "calm").rename("x").to_csv(HERE / "calm_break_other_coins.csv", float_format="%.6g")
    if w == "years":
        import candles
        px = candles.panel("1h"); print("the 25 coins on Binance, hours, 2018 to 2021 (minutes gave 1.23)"); D, T = by_hour(px, pd.Timestamp("2018-01-01"), pd.Timestamp("2021-12-31 23:00"), states.limit()); save("25 coins, hours, 2018 to 2021", tell(D, T))
        k = {x: {} for x in ("open", "high", "low", "close")}
        for c in ("BTC", "ETH", "LTC", "XRP", "XMR", "ZEC"):
            d = pd.read_csv(fast.cs.LOCAL / f"joined/kraken_{c}USD_1h.csv", usecols=["timestamp", *k]); d.index = pd.to_datetime(d.timestamp); d = d[~d.index.duplicated()][:"2017-12-31"]; d = d[d.index[0] + pd.Timedelta("90D"):].asfreq("h")
            for x in k: k[x][c] = d[x]
        P = {x: pd.DataFrame(v) for x, v in k.items()}; print("Kraken spot, hours, to 2017"); D, T = by_hour(P, P["close"].index[0].normalize() + pd.Timedelta("1D"), pd.Timestamp("2017-12-31 23:00")); save("Kraken, hours, to 2017", tell(D, T)); print("from 2016 only:"); save("Kraken, hours, 2016 and 2017", tell(D, T, "2016"))
