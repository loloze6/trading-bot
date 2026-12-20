"""Stage (d), funding's live source (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md): Kraken Futures' public
tickers and historicalfundingrates, polled every 10 s from START to STOP (UTC), for BTC, ETH, ADA: when each hour's
row appears in the history, whether it equals the ticker's current rate and the prediction given before the hour.

  python3 -I funding_probe.py START_ISO STOP_ISO OUT.jsonl     (public endpoints, no key)
Why this cannot leak: it records what the exchange publishes, with the time it was seen; no decision reads it."""
import json, sys, time, urllib.request, datetime as dt
SYMS = ["PF_XBTUSD", "PF_ETHUSD", "PF_ADAUSD"]
start, stop, out = dt.datetime.fromisoformat(sys.argv[1]), dt.datetime.fromisoformat(sys.argv[2]), sys.argv[3]
def get(url):
    with urllib.request.urlopen(url, timeout=15) as r:
        return json.load(r)
while dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) < start:
    time.sleep(1)
with open(out, "a") as f:
    while dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) < stop:
        seen = dt.datetime.now(dt.timezone.utc).isoformat()
        rec = {"seen": seen}
        try:
            t = {x["symbol"]: x for x in get("https://futures.kraken.com/derivatives/api/v3/tickers")["tickers"]
                 if x.get("symbol") in SYMS}
            rec["tickers"] = {s: {k: t[s].get(k) for k in ("relativeFundingRate", "relativeFundingRatePrediction")}
                              for s in SYMS if s in t}
            for s in SYMS:
                r = get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={s}")["rates"]
                rec.setdefault("history_last", {})[s] = r[-1]
                rec.setdefault("history_first", {})[s] = r[0]["timestamp"]
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
        f.write(json.dumps(rec) + "\n"); f.flush()
        time.sleep(10)
