"""Stage (d), series #4's live source (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md): Coinbase Exchange's public
hourly candles (BTC-USD, ETH-USD, ADA-USD), polled every 10 s from START to STOP (UTC): when the hour's candle appears
and whether it changes afterwards.

  python3 -I coinbase_probe.py START_ISO STOP_ISO OUT.jsonl     (public endpoint, no key)
Why this cannot leak: it records what the exchange publishes, with the time it was seen; no decision reads it."""
import json, sys, time, urllib.request, datetime as dt
start, stop, out = dt.datetime.fromisoformat(sys.argv[1]), dt.datetime.fromisoformat(sys.argv[2]), sys.argv[3]
while dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) < start:
    time.sleep(1)
with open(out, "a") as f:
    while dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) < stop:
        rec = {"seen": dt.datetime.now(dt.timezone.utc).isoformat()}
        try:
            for p in ("BTC-USD", "ETH-USD", "ADA-USD"):
                req = urllib.request.Request(f"https://api.exchange.coinbase.com/products/{p}/candles?granularity=3600",
                                             headers={"User-Agent": "research-data-check/1.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    rec[p] = json.load(r)[:3]       # newest first: [time, low, high, open, close, volume]
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
        f.write(json.dumps(rec) + "\n"); f.flush()
        time.sleep(10)
