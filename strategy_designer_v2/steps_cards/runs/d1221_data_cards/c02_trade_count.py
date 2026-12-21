"""Card #2, how many trades and how large (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md). Coverage of
the trade count in the bot's own daily bars (trading-bot/local_data/kraken_<COIN>USD_1d.csv, column number_of_trades),
the 24 live coins (dates and counts only for the five final coins).
The rule, fixed before: per coin, the first and last day, the days missing between them, the days with a count of 0
(a day without a trade), the days with the count empty.
Why this cannot leak: it reads stored files after the fact; no decision reads it. Writes c02_trade_count.json."""
import csv, json, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "TRX", "XRP", "XLM", "SOL", "UNI", "LINK", "SHIB"]
out = {}
for c in COINS:
    rows = list(csv.DictReader(open(LOCAL / f"kraken_{c}USD_1d.csv")))
    days = [r["timestamp"][:10] for r in rows]
    d0, d1 = dt.date.fromisoformat(days[0]), dt.date.fromisoformat(days[-1])
    out[c] = {"first": days[0], "last": days[-1], "days": len(rows), "missing": (d1 - d0).days + 1 - len(set(days)),
              "count_zero": sum(1 for r in rows if r["number_of_trades"] not in ("", None) and float(r["number_of_trades"]) == 0),
              "count_empty": sum(1 for r in rows if r["number_of_trades"] in ("", None))}
(HERE / "c02_trade_count.json").write_text(json.dumps(out, indent=1))
for c, v in out.items():
    print(c, v)
