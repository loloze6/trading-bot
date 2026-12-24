"""What do the first minutes after the hour cost on Kraken Futures? The recorder: public order books only. ONLY COSTS ARE READ: these days are after 2026-08-31, so no return, no signal and no strategy
result is computed on them, here or in cost.py. No order is sent, no key is used.
  nohup VENV_PYTHON record.py UNTIL(UTC, 2026-12-24T23:10) &      appends to ~/first_minute_books.jsonl, outside git (one line a coin and moment), copied to books.jsonl at each save; python record.py once: one round now, printed
- The 25 research coins. Around each full hour: 60, 30 and 2 seconds before, then 0, 5, 10, 20, 40, 60, 120, 180 and 300 seconds after. Around minute 30, the quiet moment: 2 s before, 0, 5, 20, 60, 300 s.
- A line: moment asked (`at`, `off` in seconds), when the answer came (`got`, seconds after the moment `at`), the middle price, half the spread, and for orders of 25, 250, 1,000 and 5,000 USD the
  average price paid by a purchase and received by a sale, walking the book, in bps from that same middle price (null: the book is too thin).
- `calm`: once an hour, the SIZE of each coin's last closed hour beside its usual one (average of 720 hours, Kraken's mark price): |move| / usual, WITHOUT its direction: it says how agitated the hour is.
Why this can't leak: nothing recorded here chooses a strategy; the direction of moves is never stored but as the middle prices themselves, read only to measure the distance paid."""
import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent; LIVE = Path.home() / "first_minute_books.jsonl"; SIZES = [25, 250, 1000, 5000]; COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE SUI LDO ONDO TAO PEPE".split()
HOUR, HALF = [-60, -30, -2, 0, 5, 10, 20, 40, 60, 120, 180, 300], [-2, 0, 5, 20, 60, 300]; sym = lambda c: "PF_" + {"BTC": "XBT"}.get(c, c) + "USD"
def get(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=8).read())
def paid(levels, usd):
    left, qty = usd, 0.0
    for p, q in levels:
        x = min(left, p * q); qty += x / p; left -= x
        if left <= 1e-9: return usd / qty
    return None
def book(c, at, off):
    r = {"coin": c, "at": at, "off": off}
    try:
        o = get(f"https://futures.kraken.com/derivatives/api/v3/orderbook?symbol={sym(c)}")["orderBook"]; r["got"] = round(time.time() - at, 2); b, a = sorted(o["bids"], key=lambda x: -x[0]), sorted(o["asks"], key=lambda x: x[0]); m = (b[0][0] + a[0][0]) / 2; f = lambda l, s: [None if (p := paid(l, z)) is None else round(s * (p / m - 1) * 1e4, 2) for z in SIZES]
        return r | {"mid": float(f"{m:.8g}"), "half": round((a[0][0] / m - 1) * 1e4, 2), "buy": f(a, 1), "sell": f(b, -1)}
    except Exception as e: return r | {"error": type(e).__name__}
def calm(c, hour):
    try:
        k = get(f"https://futures.kraken.com/api/charts/v1/mark/{sym(c)}/1h?from={hour - 723 * 3600}&to={hour - 1}")["candles"]; x = [float(q["close"]) for q in k if q["time"] / 1000 < hour]; assert k[-1]["time"] / 1000 == hour - 3600; m = [abs(p / q - 1) for p, q in zip(x[1:], x)]; return {"coin": c, "hour": hour, "calm": round(m[-1] / (sum(m[-720:]) / len(m[-720:])), 3), "hours": len(m)}
    except Exception as e: return {"coin": c, "hour": hour, "error": type(e).__name__}
def write(rows):
    with LIVE.open("a") as f: f.writelines(json.dumps(r) + "\n" for r in rows)
if __name__ == "__main__":
    assert sorted(COINS) == sorted(set(COINS)) and len(COINS) == 25
    with ThreadPoolExecutor(25) as ex:
        if sys.argv[1] == "once":
            t = int(time.time()); R = list(ex.map(lambda c: book(c, t, 0), COINS)); [print(json.dumps(r)) for r in R]; print([calm(c, t // 3600 * 3600) for c in ("BTC", "PEPE")]); sys.exit()
        end = datetime.fromisoformat(sys.argv[1]).replace(tzinfo=timezone.utc).timestamp(); done = time.time()
        while done < end:
            h = int(done // 3600) * 3600; plan = sorted([(x + o, x, o, n) for x, O, n in ((h, HOUR, "hour"), (h + 1800, HALF, "half"), (h + 3600, HOUR, "hour"), (h + 5400, HALF, "half")) for o in O] + [(h + 420, h, None, "calm"), (h + 4020, h + 3600, None, "calm")]); w, at, off, kind = next(p for p in plan if p[0] > done); time.sleep(max(0, w - time.time())); done = w
            if time.time() - w > 3 and kind != "calm": continue       # missed: never recorded as if on time
            write(list(ex.map(lambda c: calm(c, at) if kind == "calm" else book(c, at, off), COINS)))
