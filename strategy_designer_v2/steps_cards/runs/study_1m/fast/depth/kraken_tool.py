"""Can Kraken Futures' money within 1 % of the price be rebuilt from its order events? Before step A.   VENV_PYTHON kraken_tool.py enough | live | compare -> kraken_tool.json
enough: on Binance's own data, 2023-24: rule 2's signal (coins averaged, own 30-day habit and deviation, 120-hour average) made from 1, 2, 4, 6 or 12 single rows a day in place of every hour's average: its link with the real one. No price, no gain.
live:   the public live order book of the 25 coins (Kraken Futures, no key), 6 rounds 5 minutes apart -> /root/depth/live.jsonl. A tool check on today's books (2026-12-24), as spread/book.py's: only the imbalance is kept, no price.
compare: the same instants rebuilt from the order events (spread/book.py) with windows of 1, 15 and 60 minutes, beside the live ones. TOOL GOOD ENOUGH if one window's imbalance follows the live one at 0.8 or more over the coins and rounds, each coin's
  average taken out, or 0.8 for the coins' average. Written before the result."""
import json, sys, time, urllib.request; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "spread"), str(HERE)]; import book, measure as M
L = Path("/root/depth/live.jsonl"); WIN = {"1 min": (60000, 1), "15 min": (900000, 8), "60 min": (3600000, 20)}
def imb(b, a):
    b, a = sorted(b, key=lambda q: -q[0]), sorted(a, key=lambda q: q[0])
    if not b or not a: return None
    m = (b[0][0] + a[0][0]) / 2; x, y = sum(p * q for p, q in b if p >= m * .99), sum(p * q for p, q in a if p <= m * 1.01); return [round((x - y) / (x + y), 4), round(x + y)] if x + y else None
def save(k, v): f = HERE / "kraken_tool.json"; o = json.loads(f.read_text()) if f.exists() else {}; o[k] = v; f.write_text(json.dumps(o, indent=0) + "\n"); print(k, json.dumps(v))
def enough():
    I = {k: {} for k in ("mean", "last")}
    for c in M.COINS: b = pd.read_pickle(M.D / f"book_{c}.pkl"); [I[k].__setitem__(c, ((b[k][-1] - b[k][1]) / (b[k][-1] + b[k][1])).where(b["n"].squeeze() >= 30)) for k in I]
    idx = pd.date_range("2023-01-01", "2024-12-31 23:00", freq="h"); I = {k: pd.DataFrame(v).reindex(idx) for k, v in I.items()}
    def sig(x, per):       # per: moments a day; 30 days = 30 x per rows
        n = 30 * per; h = x - x.rolling(n, min_periods=n // 2).mean(); h = (h / h.rolling(n, min_periods=n // 2).std()).clip(-3, 3); m = h.mean(axis=1).where(x.notna().sum(axis=1) >= 8); z = m / m.rolling(n, min_periods=n // 2).std(); return (-z / 2).clip(-1, 1).fillna(0).rolling(5 * per, min_periods=1).mean(), m
    ref, rm = sig(I["mean"], 24); o = {}
    for per in (1, 2, 4, 6, 12): p, m = sig(I["last"][I["last"].index.hour % (24 // per) == 0], per); j = pd.concat([ref, p], axis=1).dropna()["2023-03-01":]; o[f"{per} a day"] = round(float(j.corr().iloc[0, 1]), 2)
    save("enough: rule 2 from single rows, link with the real one", o)
def live():
    U = "https://futures.kraken.com/derivatives/api/v3/orderbook?symbol=PF_{}USD"
    def one(c):
        try: d = json.loads(urllib.request.urlopen(urllib.request.Request(U.format("XBT" if c == "BTC" else c), headers={"User-Agent": "research-client"}), timeout=20).read()); return {"c": c, "t": int(time.time() * 1000), "x": imb([tuple(map(float, q)) for q in d["orderBook"]["bids"]], [tuple(map(float, q)) for q in d["orderBook"]["asks"]]), "rows": [len(d["orderBook"][s]) for s in ("bids", "asks")]}
        except Exception as e: return {"c": c, "error": str(e)[:80]}
    for i in range(6):
        with ThreadPoolExecutor(8) as ex, L.open("a") as f: r = list(ex.map(one, M.COINS)); f.writelines(json.dumps(q) + "\n" for q in r)
        print(i, sum("x" in q for q in r), next((q for q in r if "error" in q), ""), r[0], flush=True)
        if i < 5: time.sleep(300)
def compare():
    Q = [q for q in map(json.loads, L.open()) if q.get("x")]
    def one(q):
        o = {}
        for n, (sp, pg) in WIN.items():
            try: o[n] = imb(*book.rebuild(book.events(q["c"], q["t"] - 300, 1, pg, sp), book.events(q["c"], q["t"] - 300, -1, pg, sp), q["t"] - 300))
            except RuntimeError: o[n] = None
        return o
    with ThreadPoolExecutor(20) as ex: R = list(ex.map(one, Q))
    D = pd.DataFrame([{"c": q["c"], "r": i // 25, "live": q["x"][0], "money": q["x"][1], **{n: (v[0] if v else np.nan) for n, v in r.items()}, **{f"m {n}": (v[1] if v else np.nan) for n, v in r.items()}} for i, (q, r) in enumerate(zip(Q, R))]); D.to_pickle("/root/depth/compare.pkl"); o = {}
    for n in WIN: e = D[["live", n]] - D.groupby("c")[["live", n]].transform("mean"); g = D.groupby("r")[["live", n]].mean(); o[n] = {"books": int(D[n].notna().sum()), "money seen, share of live, middle": round(float((D[f"m {n}"] / D.money).median()), 2), "link, all": round(float(D[["live", n]].corr().iloc[0, 1]), 2), "link, coin's average out": round(float(e.corr().iloc[0, 1]), 2), "link, coins' average (6 rounds only)": round(float(g.corr().iloc[0, 1]), 2)}
    save("compare with live books", o)
if __name__ == "__main__": {"enough": enough, "live": live, "compare": compare}[sys.argv[1]]()
