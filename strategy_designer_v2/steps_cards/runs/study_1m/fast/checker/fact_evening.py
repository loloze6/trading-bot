"""C20: do Kraken Futures' books empty at 22:00 UTC every evening since about 10 June 2026? Rebuilt from raw order events, my own book, my own evenings and mostly other coins.
  CACHE=DIR VENV_PYTHON fact_evening.py    -> fact_evening.json    (events kept in CACHE/ev)
Drawn before any answer (seed 11): 8 evenings from 12 June to 30 August 2026, 4 from 1 April to 31 May; and 21:00 UTC on 4 of the 8. Coins: ADA DOT LINK ATOM GRT CRV UNI FIL.
Book at a moment: every order seen in the events of the 14 minutes before, and every order a later event (to 22:06) shows was standing; of two that cross, the older is dead. An order nobody touched in those 20 minutes is missed: so a second reading that owes nothing to the book, the TRADES: how far from the mark they were done, minute by minute.
HOLDS if on 7 evenings of 8 since 12 June the middle coin's cost of 250 USD at 22:00:20 is twice that of 21:59 or more, and on 1 of 4 at most before. MORE WEAKLY if the trades do not show it.
Why this can't leak: costs at past moments to 2026-08-31; no gain read."""
import json, os, random; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
from candle_check import get
C = Path(os.environ["CACHE"]) / "ev"; C.mkdir(exist_ok=True); COINS = "ADA DOT LINK ATOM GRT CRV UNI FIL".split(); AT = {"21:59:00": -60, "22:00:05": 5, "22:00:20": 20, "22:00:40": 40, "22:01:00": 60, "22:02:00": 120, "22:03:00": 180, "22:05:00": 300}
def read(kind, c, a, b):
    out, tok = [], None
    for _ in range(150):
        r = get(f"https://futures.kraken.com/api/history/v3/market/PF_{c}USD/{kind}?since={a}&before={b}&sort=asc&count=1000" + (f"&continuationToken={tok}" if tok else "")); out += r["elements"]; tok = r.get("continuationToken")
        if not tok: return out, True
    return out, False
def cost(live, z=250.):
    s = {d: sorted(((o["p"], o["q"], o["t"]) for o in live.values() if o["d"] == d), reverse=d == "Buy") for d in ("Buy", "Sell")}; b, a = s["Buy"], s["Sell"]
    while b and a and b[0][0] >= a[0][0]: (b if b[0][2] < a[0][2] else a).pop(0)
    if not b or not a: return None
    m = (b[0][0] + a[0][0]) / 2; r = []
    for side, g in ((b, -1), (a, 1)):
        need = z; paid = got = 0.
        for p, q, _ in side:
            t = min(need, p * q); paid += t; got += t / p; need -= t
            if need <= 1e-9: break
        if need > 1e-9: return None
        r.append(g * (paid / got / m - 1) * 1e4)
    near = sum(p * q for p, q, _ in b + a if abs(p / m - 1) < .002); return [5 + float(np.mean(r)), near, m]
def one(j):
    c, day, H = j; f = C / f"{c}_{day}_{H}.json"
    if f.exists(): return j, json.loads(f.read_text())
    T0 = int(pd.Timestamp(f"{day} {H}:00:00").timestamp() * 1000)
    try: E, whole = read("orders", c, T0 - 900000, T0 + 360000); X, _ = read("executions", c, T0 - 900000, T0 + 360000)
    except RuntimeError as e: return j, None
    slim = lambda o: {"d": o["direction"], "p": float(o["limitPrice"]), "q": float(o["quantity"]), "t": o["lastUpdateTimestamp"]}; ev = []
    for e in E:
        k, v = next(iter(e["event"].items()))
        if k == "OrderPlaced": n, o = v["order"], None
        elif k == "OrderUpdated": n, o = v["newOrder"], v.get("oldOrder")
        elif k == "OrderCancelled": n, o = None, v["order"]
        else: continue
        ev.append((e["timestamp"], (n or o)["uid"], slim(n) if n and n["orderType"] != "IoC" and float(n["quantity"]) > 0 else None, slim(o) if o and o["orderType"] != "IoC" and float(o["quantity"]) > 0 else None))
    ev.sort(key=lambda e: e[0]); r = {"events": len(ev), "whole": whole}
    for nm, s in AT.items():
        t = T0 + s * 1000; live, seen = {}, set()
        for ts, u, n, o in ev:
            if ts <= t: live.pop(u, None); (live.__setitem__(u, n) if n else None)
            elif u not in seen: seen.add(u); (live.__setitem__(u, o) if o and u not in live and o["t"] <= t else None)
        r[nm] = cost(live)
    ex = [x["event"]["Execution"]["execution"] for x in X if "Execution" in x["event"]]; r["trades"] = [[x["timestamp"] - T0, float(x["price"]), float(x["quantity"]), float(x["markPrice"]) if x.get("markPrice") else None] for x in ex]; f.write_text(json.dumps(r)); return j, r
if __name__ == "__main__":
    rnd = random.Random(11); d = lambda a, b, n: sorted(str(x.date()) for x in rnd.sample(list(pd.date_range(a, b)), n)); late, early = d("2026-06-12", "2026-08-30", 8), d("2026-04-01", "2026-05-31", 4); J = [(c, x, 22) for x in late + early for c in COINS] + [(c, x, 21) for x in late[::2] for c in COINS]
    with ThreadPoolExecutor(6) as ex: R = [r for r in ex.map(one, J)]
    O = {"evenings since 12 June": late, "before": early, "read, of": [sum(r is not None for _, r in R), len(J)], "read whole": sum(bool(r and r["whole"]) for _, r in R)}; G = lambda D, H: [(j, r) for j, r in R if r and j[1] in D and j[2] == H]
    md = lambda v: round(float(np.median(v)), 1) if len(v) else None
    for n, D, H in (("since 12 June, 22:00", late, 22), ("before, 22:00", early, 22), ("since 12 June, 21:00", late, 21)):
        g = G(D, H); q = {t: [r[t][0] for _, r in g if r[t]] for t in AT}; O[n] = {"cost of 250 USD, bps a side, middle; 9 in 10 under; no price for 250 USD": {t: [md(v), round(float(np.quantile(v, .9)), 1), sum(not r[t] for _, r in g)] for t, v in q.items()}, "money within 20 bps, middle USD": {t: md([r[t][1] for _, r in g if r[t]]) for t in AT}, "worst": sorted(((round(r["22:00:20"][0], 1), j[0], j[1]) for j, r in g if r["22:00:20"]), reverse=True)[:4]}
        ev = {}
        for x in sorted({j[1] for j, _ in g}): a, b = [[(r[t][0] if r[t] else 1e4) for j, r in g if j[1] == x] for t in ("21:59:00", "22:00:20")]; ev[x] = [md(a), md(b)]
        O[n]["evening by evening: 1 minute before, 20 s after (middle coin)"] = ev; O[n]["evenings twice as dear"] = f"{sum(b >= 2 * a for a, b in ev.values())} of {len(ev)}"; w = {k: [abs(p / m - 1) * 1e4 for _, r in g for t, p, q_, m in r["trades"] if m and lo <= t / 1000 < hi] for k, lo, hi in (("the 10 minutes before", -600, 0), ("first minute", 0, 60), ("second", 60, 120), ("minutes 4 to 6", 180, 360))}; O[n]["trades: how far from the mark, bps, middle, 9 in 10 under, trades a minute and coin"] = {k: [md(v), round(float(np.quantile(v, .9)), 1) if v else None, round(len(v) / max(len(g), 1) / (10 if "10" in k else 3 if "4" in k else 1), 2)] for k, v in w.items()}
        O[n]["by coin, 20 s after, middle"] = {c: md([r["22:00:20"][0] for j, r in g if j[0] == c and r["22:00:20"]]) for c in COINS}
    print(json.dumps(O, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
