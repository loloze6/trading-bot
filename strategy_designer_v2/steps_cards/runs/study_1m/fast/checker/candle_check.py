"""Kraken Futures' hourly TRADE candles against the trades themselves (public executions, no key).
  VENV_PYTHON candle_check.py   -> candle_check.json     coins and days fixed before any answer was seen
BTC: the first 2 hours of each day only (too many trades); the others: whole days. For every hour with a trade: is the open the first trade of the hour or the close before; is the low (high) the lowest (highest) of its own trades.
Why this can't leak: finished hours, 2022-09 to 2026-08, days finding 11 was read on; it describes the data, it earns nothing."""
import json, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
COINS = {"BTC": "XBT", "GRT": "GRT", "CRV": "CRV", "ZEC": "ZEC"}; DAYS = [f"{y}-{m}" for y in (2023, 2024, 2025, 2026) for m in ("03-05", "06-12", "08-20")]
def get(u):
    for k in range(7):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=30).read())
        except Exception as e: err = e; time.sleep(1.5 ** k)
    raise RuntimeError(err)
def trades(sym, a, b, most=400):
    """[(ms, price)] of a <= t < b, in order of the venue; the venue pages with a token"""
    out, tok, n = [], None, 0
    while True:
        r = get(f"https://futures.kraken.com/api/history/v3/market/PF_{sym}USD/executions?since={a}&before={b}&sort=asc" + (f"&continuationToken={tok}" if tok else "")); n += 1
        for e in r["elements"]:
            x = e["event"]["Execution"]["execution"]
            if a <= x["timestamp"] < b: out.append((x["timestamp"], float(x["price"])))
        tok = r.get("continuationToken")
        if not tok: return out
        if n >= most: return None
def one(j):
    c, d = j; H = 2 if c == "BTC" else 24; a = int(pd.Timestamp(d, tz="UTC").timestamp()); q = get(f"https://futures.kraken.com/api/charts/v1/trade/PF_{COINS[c]}USD/1h?from={a - 3600}&to={a + 3600 * H - 1}")["candles"]; t = trades(COINS[c], a * 1000, (a + 3600 * H) * 1000)
    if t is None: return c, d, None
    h = {}
    for ms, p in t: h.setdefault(ms // 3600000 * 3600000, []).append(p)
    rows = []
    for p, k in zip(q, q[1:]):
        v = h.get(k["time"])
        if not v: continue
        o, hi, lo, cl, old = float(k["open"]), float(k["high"]), float(k["low"]), float(k["close"]), float(p["close"])
        rows.append(dict(open_is_first=o == v[0], open_is_old=o == old, low_own=lo == min(v), high_own=hi == max(v), low_with_old=lo == min(v + [old]), high_with_old=hi == max(v + [old]), close_last=cl == v[-1], gap=abs(v[0] / old - 1) * 1e4))
    return c, d, rows
if __name__ == "__main__":
    J = [(c, d) for c in COINS for d in DAYS]; out = {}; skip = []
    with ThreadPoolExecutor(8) as ex:
        for c, d, r in ex.map(one, J):
            if r is None: skip.append(f"{c} {d}"); continue
            out.setdefault(c, []).extend(r)
    res = {c: {"hours with a trade": len(r)} | {k: round(100 * float(pd.DataFrame(r)[k].mean()), 1) for k in r[0] if k != "gap"} | {"first trade from the old close, bps, middle": round(float(pd.DataFrame(r).gap.median()), 1)} for c, r in out.items()}
    res["coin-days skipped (over 400 pages)"] = skip; print(json.dumps(res, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(res, indent=1) + "\n")
