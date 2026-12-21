"""Card #25, the rest of the market's moves (other coins' prices) (session D, 2026-12-21; record:
runs/D1221_DATA_CARDS_RUN.md). The information is read from the bot's own price bars of every coin.
THE RULE (fixed before measuring): for the 19 non-final coins, the stored daily closes (trading-bot/local_data/
kraken_<COIN>USD_1d.csv, from Kraken's downloadable files) against Kraken spot's live daily candles (`/0/public/OHLC`,
interval 1440, the last 720 days): a close revised (or different) when they differ by more than 1e-6 of it; counted.
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c25_market_moves.json.
  python3 -I .../c25_market_moves.py"""
import csv, json, time, urllib.request, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP"]
PAIR = {"BTC": "XBTUSD", "DOGE": "XDGUSD"}
out = {}
for c in COINS:
    stored = {r["timestamp"][:10]: float(r["close"]) for r in csv.DictReader(open(LOCAL / f"kraken_{c}USD_1d.csv"))}
    r = json.loads(urllib.request.urlopen(urllib.request.Request(
        f"https://api.kraken.com/0/public/OHLC?pair={PAIR.get(c, c + 'USD')}&interval=1440", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
    time.sleep(1.2)
    if r.get("error"):
        out[c] = {"error": r["error"]}
        continue
    rows = next(v for k, v in r["result"].items() if k != "last")
    live = {dt.datetime.utcfromtimestamp(int(x[0])).date().isoformat(): float(x[4]) for x in rows[:-1]}
    common = sorted(set(stored) & set(live))
    diff = [d for d in common if abs(stored[d] - live[d]) > 1e-6 * abs(live[d])]
    out[c] = {"compared": len(common), "differ": len(diff), "examples": [(d, stored[d], live[d]) for d in diff[:3]]}
(HERE / "c25_market_moves.json").write_text(json.dumps(out, indent=1))
for c, v in out.items():
    print(c, v)
print("total", sum(v.get("compared", 0) for v in out.values()), sum(v.get("differ", 0) for v in out.values()))
