"""The event table and the 20 main bets of RUN.md (rules there, written before). To 2021-12-31 only.
  /root/venv/bin/python events/study.py fetch      one-minute bars around the notices (resumable)
  /root/venv/bin/python events/study.py notices    kinds 1 to 10   -> events/results/notices.json, trades_notices.csv.gz
  /root/venv/bin/python events/study.py calendar   kinds 11 to 20  -> events/results/calendar.json
Entry: the first price at or after the event + 1 minute, and + 61 minutes. A case whose last exit falls after 2021 or whose price is missing is dropped and counted.
Why this can't leak: entries use the first price at or AFTER the time of entry; the event's time is its publication (see classify.py, fetch_openings.py, fetch_calendars.py); a way that
depends on the first hour's move is decided one minute after that hour."""
import csv, json, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import prices as P
M, H, DAY = 60_000, 3_600_000, 86_400_000; COST, WIDE = 9.5e-4, 20e-4; HOLDS = (1, 4, 24, 72); OUT = HERE / "results"; OUT.mkdir(exist_ok=True); rng = np.random.default_rng(1)
def events():
    E = pd.read_csv(HERE / "share/binance_events.csv"); E = E[E.published_ms < P.LAST]; op = {}; L = []
    first = lambda c: op.setdefault(c, P.opening(c)); seen = set(); fut = set()
    for r in E.itertuples():
        t, c, o = r.published_ms, r.coin, first(r.coin)
        if r.kind == "list":
            if o is None or not (t - 2 * H < o < t + 30 * DAY) or c in seen: continue
            seen.add(c); L.append(("1 list notice", c, t, "gate"))
        elif o is None or t < o + DAY: continue
        elif r.kind == "futures":
            if c in fut: continue
            fut.add(c); L += [("3 futures notice", c, t, ""), ("4 futures, a day after", c, t + DAY, "")]
        else: L.append(({"margin": "5 margin", "delist": "6 delist", "bnb": "7 BNB sale", "support": "8 support"}[r.kind], c, t, ""))
    L += [("2 open on Binance", c, first(c), "open") for c in sorted(seen)]
    for v, k in (("coinbase", "9 open on Coinbase"), ("upbit", "10 open on Upbit")):
        f = HERE / f"share/openings_{v}.csv"
        if not f.exists(): print("missing", f); continue
        d = pd.read_csv(f); d["t"] = pd.to_datetime(d.first_minute_utc).astype("datetime64[ms]").astype("int64")
        for r in d[d.t > d.t.min() + 7 * DAY].itertuples():
            if r.coin not in P.NEVER and first(r.coin) and r.t > first(r.coin) + 7 * DAY: L.append((k, r.coin, int(r.t), ""))
    return pd.DataFrame(L, columns=["kind", "coin", "t", "src"]).drop_duplicates().sort_values("t")
def fetch():
    E = events(); print(E.kind.value_counts().to_dict()); need, g = set(), set()
    for r in E.itertuples():
        if r.src == "gate": g |= {(r.coin, pd.Timestamp(r.t + x, unit="ms").strftime("%Y%m")) for x in (-DAY, 4 * DAY) if r.t + x < P.LAST}; continue
        for d in {(r.t + x) // DAY * DAY for x in (-H, 0, 2 * H, 5 * H + M)}:
            if d < P.LAST: p = P.pair_at(r.coin, max(r.t, d)); need |= {(p, d), ("BTCUSDT", d)} | {(P.pair_at(r.coin, d), d)}
    print("days", len(need), "gate months", len(g), flush=True)
    with ThreadPoolExecutor(24) as ex: list(ex.map(lambda x: P.fetch_day(*x), sorted(need))); list(ex.map(lambda x: P.fetch_gate(*x), sorted(g)))
def gate_at(c, t):
    a = P._day(f"GATE-{c}", pd.Timestamp(t, unit="ms").strftime("%Y%m"))
    if a is None or not len(a): return None
    i = np.searchsorted(a[:, 0], t); return a[i, 1] if i < len(a) and a[i, 0] - t <= 15 * M else None
def row(r, quick=False):
    f = (lambda t: gate_at(r.coin, t)) if r.src == "gate" else (lambda t: (P.quarter if quick else P.at)(r.coin, t)); b = lambda t: (P.quarter if quick else P.at)("BTC", t)
    def mv(a, z):
        x, y, u, v = f(a), f(z), b(a), b(z); return (np.nan, np.nan) if None in (x, y, u, v) or z >= P.LAST else (y / x - 1, y / x - v / u)
    o = {"kind": r.kind, "coin": r.coin, "t": r.t}
    if r.src != "open": o["-24h"], o["-24h*"] = mv(r.t - DAY, r.t - M); o["-1h"], o["-1h*"] = mv(r.t - H, r.t - M); o["at once"], o["at once*"] = mv(r.t - M, r.t + M)
    for e, n in ((M, "1m"), (61 * M, "61m")):
        for h in HOLDS: o[f"{n}+{h}h"], o[f"{n}+{h}h*"] = mv(r.t + e, r.t + e + h * H)
    return o
def tstat(x, day):
    x = pd.Series(np.asarray(x, float)).groupby(np.asarray(day)).mean().dropna(); return round(float(x.mean() / x.std() * len(x) ** .5), 2) if len(x) > 2 and x.std() > 0 else None
MAIN = {"1 list notice": (1, "1m+4h"), "2 open on Binance": (-1, "61m+72h"), "2b open, no price elsewhere": (-1, "61m+72h"), "3 futures notice": (1, "1m+4h"), "4 futures, a day after": (-1, "1m+72h"), "5 margin": (1, "1m+4h"), "6 delist": (-1, "1m+24h"),
        "7 BNB sale": (1, "1m+24h"), "8 support": (1, "1m+72h"), "9 open on Coinbase": (-1, "61m+72h"), "10 open on Upbit": (-1, "61m+24h")}
def notices():
    E = events(); T = pd.DataFrame([row(r) for r in E.itertuples()]); T["day"] = T.t // DAY
    # kinds 1 and 2 ask for a coin already traded elsewhere: a Gate.io price a day before the notice, of the same coin (within 30 % of Binance's an hour after its opening there)
    def same(c, t): a, b = gate_at(c, P.opening(c) + H), P.at(c, P.opening(c) + H); return gate_at(c, t - DAY) is not None and a is not None and b is not None and abs(a / b - 1) < .3
    old = {r.coin: same(r.coin, r.t) for r in T[T.kind == "1 list notice"].itertuples()}; print("listed coins", len(old), "already on Gate.io", sum(old.values()))
    T = T[~T.kind.str.startswith("1 ") | T.coin.map(old)]; T.loc[T.kind.str.startswith("2 ") & ~T.coin.map(old).fillna(False).astype(bool), "kind"] = "2b open, no price elsewhere"; T.to_csv(OUT / "trades_notices.csv.gz", index=False, float_format="%.6g"); out = {}
    cols = [c for c in T.columns if c not in ("kind", "coin", "t", "day") and not c.endswith("*")]
    for k in MAIN:
        x = T[T.kind == k]
        if not len(x): print(k, "no case"); continue
        y = pd.to_datetime(x.t, unit="ms").dt.year; tab = {}
        for c in cols:
            v = x[c].dropna()
            if len(v): tab[c] = {"cases": len(v), "mean %": round(100 * v.mean(), 2), "middle %": round(100 * v.median(), 2), "less BTC, mean %": round(100 * x[c + "*"].mean(), 2), "less BTC, middle %": round(100 * x[c + "*"].median(), 2), "up, of 100": round(100 * (v > 0).mean()), "t": tstat(x[c], x.day), "t less BTC": tstat(x[c + "*"], x.day)}
        w, h = MAIN[k]; q = x.dropna(subset=[h]); g = w * q[h]; late = "61m" + h[h.index("+"):] if h.startswith("1m") else None; fake = []
        if q.empty: out[k] = {"no price": len(x)}; print(k, "no price"); continue
        if k.split()[0] not in ("1", "2", "2b"):
            e = M if h.startswith("1m") else 61 * M; hh = int(h.split("+")[1][:-1]) * H
            for r in q.itertuples():
                for s in rng.integers(7 * DAY, 60 * DAY, 20) * rng.choice([-1, 1], 20):
                    a, z = r.t + s + e, r.t + s + e + hh; u, v = (P.quarter(r.coin, a), P.quarter(r.coin, z)) if z < P.LAST else (None, None)
                    if u and v: fake.append(w * (v / u - 1))
        o = {"bet": f"{'long' if w > 0 else 'short'} {h}", "cases": len(q), "dropped": len(x) - len(q), "days": int(q.day.nunique()), "by year": y.value_counts().sort_index().to_dict(), "gain before costs, bps": round(1e4 * g.mean()), "after 9.5 a side": round(1e4 * (g.mean() - 2 * COST)), "after 20 a side": round(1e4 * (g.mean() - 2 * WIDE)),
             "t after costs": tstat(g - 2 * COST, q.day), "right, of 100": round(100 * (g > 0).mean()), "less BTC, bps": round(1e4 * w * q[h + "*"].mean()), "t less BTC after costs": tstat(w * q[h + "*"] - 2 * COST, q.day), "same coins, random dates, bps": round(1e4 * np.mean(fake)) if fake else None, "without its 3 best cases, bps": round(1e4 * np.sort(g)[:-3].mean()) if len(g) > 5 else None}
        if late: o["an hour late, after 9.5 a side, bps"] = round(1e4 * (w * x[late].mean() - 2 * COST)); o["an hour late, t"] = tstat(w * x[late] - 2 * COST, x.day)
        out[k] = {"main bet": o, "table": tab}; print("\n##", k, json.dumps(o)); print(pd.DataFrame(tab).T.to_string())
    (OUT / "notices.json").write_text(json.dumps(out, indent=1) + "\n")
def calendar():
    C = pd.read_csv(HERE / "share/calendar.csv"); C["t"] = pd.to_datetime(C.utc).astype("datetime64[ms]").astype("int64"); C = C[(C.t < P.LAST) & (C.t > P.btc()[0][0] + 90 * DAY)]; import fast_coins; out = {}
    def mv(a, z, coins):
        x = [(P.quarter(c, a), P.quarter(c, z)) for c in coins] if z < P.LAST else []; x = [v / u - 1 for u, v in x if u and v]; return float(np.mean(x)) if x else np.nan
    live = lambda t: [c for c in fast_coins.COINS if P.opening(c) and P.opening(c) + 90 * DAY < t]
    for k in ("fomc", "cpi", "jobs", "expiry_week", "expiry_month", "expiry_quarter"):
        R = []
        for r in C[C.kind == k].itertuples():
            cs = live(r.t); o = {"t": r.t, "ahead": r.known_ahead, "first hour": mv(r.t, r.t + H, cs)}; e = r.t + H + 15 * M
            for n, c in (("coins", cs), ("BTC", ["BTC"])):
                for a, z, s in ((-72, -.25, "-72h"), (-24, -.25, "-24h"), (-4, -.25, "-4h"), (0, 1, "+1h"), (0, 4, "+4h"), (0, 24, "+24h"), (0, 72, "+72h")): o[f"{n} {s}"] = mv(int(r.t + a * H), int(r.t + z * H), c)
                for h in (4, 24, 72): o[f"{n} follow {h}h"] = np.sign(o["first hour"] if n == "coins" else o["BTC +1h"]) * mv(e, e + h * H, c)
            R.append(o)
        T = pd.DataFrame(R); T["day"] = T.t // DAY; y = pd.to_datetime(T.t, unit="ms").dt.year.value_counts().sort_index().to_dict(); tab = {}
        for c in T.columns[3:-1]:
            u = T[T.ahead == 1] if "-" in c else T; v = u[c].dropna(); tab[c] = {"cases": len(v), "mean bps": round(1e4 * v.mean()), "middle bps": round(1e4 * v.median()), "up, of 100": round(100 * (v > 0).mean()), "t": tstat(u[c], u.day), "t after 19 bps, long": tstat(u[c] - 2 * COST, u.day), "t after 19 bps, short": tstat(-u[c] - 2 * COST, u.day)}
        out[k] = {"by year": y, "table": tab}; print("\n##", k, y); print(pd.DataFrame(tab).T.to_string())
    d = [mv(t, t + DAY, live(t)) for t in range(int(P.btc()[0][0] + 100 * DAY), int(P.LAST - 2 * DAY), DAY)]; out["any day, 24 h, coins, bps"] = round(1e4 * np.nanmean(d)); print("any day, 24 h, coins:", out["any day, 24 h, coins, bps"]); (OUT / "calendar.json").write_text(json.dumps(out, indent=1) + "\n")
if __name__ == "__main__": {"fetch": fetch, "notices": notices, "calendar": calendar}[sys.argv[1]]()
