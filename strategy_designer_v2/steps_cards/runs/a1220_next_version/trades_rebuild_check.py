"""Rebuild 3 days of hourly bars from Kraken's public trades (extend_kraken_hourly.trade_bars, unchanged; its cache
redirected to the scratchpad) and compare with the stored hourly file. Writes nothing in the repository."""
import csv, datetime as dt, json, sys, time
from pathlib import Path
sys.path.insert(0, "/home/user/trading-bot/trading-bot/tools"); sys.path.insert(0, "/home/user/trading-bot/trading-bot")
import extend_kraken_hourly as E
E.CACHE = Path("/tmp/claude-0/s/609300344799/scratchpad/trades_check/cache")
UTC = dt.timezone.utc
out = {}
for coin in ("BTC", "ZEC"):
    a = dt.datetime(2026, 11, 14, tzinfo=UTC); b = a + dt.timedelta(days=3)
    t0 = time.time()
    bars, calls = E.trade_bars(coin, int(a.timestamp()), int(b.timestamp()), print)
    secs = time.time() - t0
    stored = {}
    for r in csv.DictReader(open(f"/home/user/trading-bot/trading-bot/local_data/kraken_{coin}USD_1h.csv")):
        t = dt.datetime.strptime(r["timestamp"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC)
        if a <= t < b:
            stored[int(t.timestamp())] = r
    hours = sorted(set(bars) | set(stored)); eq = 0; diffs = []
    for h in hours:
        x, s = bars.get(h), stored.get(h)
        if x is None or s is None:
            diffs.append((h, "missing in " + ("trades" if x is None else "file"))); continue
        cl = abs(float(x[3]) - float(s["close"])); vol = abs(float(x[4]) - float(s["volume"])) / max(1e-12, float(s["volume"]))
        n = int(x[5]) - int(float(s["number_of_trades"] or 0))
        if cl == 0 and vol <= 1e-9 and n == 0: eq += 1
        else: diffs.append((h, round(cl, 8), round(vol, 6), n))
    out[coin] = {"hours": len(hours), "equal": eq, "different": len(diffs), "first_diffs": diffs[:5], "calls": calls,
                 "seconds": round(secs), "calls_per_day": round(calls / 3, 1)}
    print(coin, json.dumps(out[coin]))
json.dump(out, open("/tmp/claude-0/s/609300344799/scratchpad/trades_check/result.json", "w"), indent=1)
