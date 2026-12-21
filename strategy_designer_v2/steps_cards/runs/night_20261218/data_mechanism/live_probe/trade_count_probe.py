"""Stage (d), the trade count's live source (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md): Kraken spot's public
OHLC (hourly), polled every 10 s from START to STOP (UTC), for XBTUSD, ETHUSD, ADAUSD: each hour's bar's count (the 8th
field) as seen before and after the hour's end, to see when it is final.

  python3 -I trade_count_probe.py START_ISO STOP_ISO OUT.jsonl     (public endpoint, no key)
Why this cannot leak: it records what the exchange publishes, with the time it was seen; no decision reads it."""
import json, sys, time, urllib.request, datetime as dt
PAIRS = ["XBTUSD", "ETHUSD", "ADAUSD"]
start, stop, out = dt.datetime.fromisoformat(sys.argv[1]), dt.datetime.fromisoformat(sys.argv[2]), sys.argv[3]
while dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) < start:
    time.sleep(1)
with open(out, "a") as f:
    while dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) < stop:
        rec = {"seen": dt.datetime.now(dt.timezone.utc).isoformat()}
        try:
            for p in PAIRS:
                with urllib.request.urlopen(f"https://api.kraken.com/0/public/OHLC?pair={p}&interval=60", timeout=15) as r:
                    d = json.load(r)
                key = [k for k in d["result"] if k != "last"][0]
                rows = d["result"][key][-3:]
                rec[p] = {"last": d["result"]["last"], "bars": [[r[0], r[4], r[6], r[7]] for r in rows]}  # time, close, volume, count
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
        f.write(json.dumps(rec) + "\n"); f.flush()
        time.sleep(10)
