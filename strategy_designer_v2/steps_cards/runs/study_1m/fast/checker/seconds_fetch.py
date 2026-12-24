"""Raw material for the checks of C17 (follow) and C18 (quote): Kraken Futures' order events and trades (public history), Binance's perpetual trades (archive), on their 36 drawn windows (plan.json).
  CACHE=DIR VENV_PYTHON seconds_fetch.py CRV|ETH    -> CACHE/fq/COIN_DAY.pkl: events, trades, Binance's trades
CRV: every window, an hour, after a lead of 10 minutes. ETH: 12 of the 36 (the first 2 agitated and the first 2 calm of each year: 0.4 million events each), ten minutes after a lead of 60 s.
Why this can't leak: finished public events; nothing after 2026-08-31 is asked for."""
import io, json, os, sys, urllib.request, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
from candle_check import get
D = Path(os.environ["CACHE"]) / "fq"; PLAN = json.loads((D / "plan.json").read_text()); ms = lambda s: int(pd.Timestamp(s).timestamp() * 1000)
SPAN = {"CRV": (600, 3600, 60), "ETH": (60, 600, 3)}     # lead, length, piece: seconds
def chosen(c):
    if c != "ETH": return PLAN
    o = []
    for y in ("2024", "2025", "2026"):
        for k in ("agitated", "calm"): o += [p for p in PLAN if p["day"][:4] == y and p["kind"] == k][:2]
    return o
def pages(c, kind, a, b):
    out, tok = [], None
    while True:
        r = get(f"https://futures.kraken.com/api/history/v3/market/PF_{c}USD/{kind}?since={a}&before={b}&sort=asc&count=1000" + (f"&continuationToken={tok}" if tok else "")); out += r["elements"]; tok = r.get("continuationToken")
        if not tok: return out
def slim(e):
    """t, kind, id, side, type, price, size, old price, old size, last change of the order before this event, reason, error, id of the event"""
    k, v = next(iter(e["event"].items())); o = v.get("newOrder") or v.get("order"); q = v.get("oldOrder") or (v.get("order") if k == "OrderCancelled" else None); f = lambda x: float(x) if x not in (None, "") else np.nan
    if o is None: return None
    return (e["timestamp"], k, o["uid"], 1 if o["direction"] == "Buy" else -1, o["orderType"], f(o.get("limitPrice")), f(o["quantity"]), f(q.get("limitPrice")) if q else np.nan, f(q["quantity"]) if q else np.nan, q["lastUpdateTimestamp"] if q else 0, v.get("reason"), v.get("orderError"), e["uid"])
def trade(e): x = e["event"]["Execution"]["execution"]; return (x["timestamp"], float(x["price"]), float(x["quantity"]), 1 if x["takerOrder"]["direction"] == "Buy" else -1, x["makerOrder"]["uid"], x["takerOrder"]["uid"])
def binance(c, day, a, b):
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/daily/aggTrades/{c}USDT/{c}USDT-aggTrades-{day}.zip", headers={"User-Agent": "research-client"}), timeout=120).read())); x = pd.read_csv(z.open(z.namelist()[0]), usecols=["price", "quantity", "transact_time", "is_buyer_maker"]); x = x[(x.transact_time >= a) & (x.transact_time < b)]; return x.sort_values("transact_time", kind="stable").to_numpy(float)
def one(c, p, ex):
    f = D / f"{c}_{p['day']}.pkl"
    if f.exists(): return
    lead, long, piece = SPAN[c]; s = ms(f"{p['day']} {p['start']}"); a, b = s - lead * 1000, s + long * 1000; cut = list(range(a, b, piece * 1000)) + [b]; seen, E = set(), []
    for r in ex.map(lambda q: [slim(e) for e in pages(c, "orders", *q)], list(zip(cut, cut[1:]))):
        for e in r:
            if e and e[-1] not in seen: seen.add(e[-1]); E.append(e)
    T = [trade(e) for e in pages(c, "executions", a, b)]; B = binance(c, p["day"], a - 600000, b); E.sort(key=lambda e: e[0]); T.sort(key=lambda e: e[0]); pd.to_pickle({"start": s, "a": a, "b": b, "events": E, "trades": T, "binance": B, "kind": p["kind"]}, f); print(f.stem, len(E), len(T), len(B), flush=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(20) as ex:
        for p in chosen(sys.argv[1]): one(sys.argv[1], p, ex)
    print("done")
