"""When can the bot read a new value live? (session D, 2026-12-20; record: runs/D1220_DATA_CARDS_RUN.md.) Around the
00:00 UTC of 2026-12-21, every 10 s from 23:58 to 00:06: Kraken's funding history (does the hour 00:00 row exist yet,
and its value) and ticker (BTC's current relative funding rate), and Bitfinex's daily lending candles (the newest
candle's day and close: when does 2026-12-20's candle stop changing, and when does 2026-12-21's appear).
The rule, fixed before: a value is "readable at" the first poll that serves it; "final at" the first poll after
which it never changes again within the probe.
  VENV_PYTHON -I .../live_probe.py OUT_JSONL
Why this cannot leak: it records what the sources serve at each moment; no decision reads it.
"""
import json, sys, time, urllib.request, datetime as dt


def get(u):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())
    except Exception as e:
        return {"error": str(e)}


def main(out):
    start = dt.datetime(2026, 12, 20, 23, 58, tzinfo=dt.timezone.utc)
    end = dt.datetime(2026, 12, 21, 0, 6, tzinfo=dt.timezone.utc)
    while dt.datetime.now(dt.timezone.utc) < start:
        time.sleep(5)
    with open(out, "a") as f:
        while dt.datetime.now(dt.timezone.utc) < end:
            t = dt.datetime.now(dt.timezone.utc).isoformat()
            h = get("https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD")
            last = h.get("rates", [{}])[-1] if "rates" in h else h
            tk = get("https://futures.kraken.com/derivatives/api/v3/tickers/PF_XBTUSD")
            tick = tk.get("ticker", {}).get("relativeFundingRate") if isinstance(tk, dict) else None
            b = get("https://api-pub.bitfinex.com/v2/candles/trade:1D:fUSD:p30/hist?limit=2")
            bl = [(dt.datetime.utcfromtimestamp(x[0] / 1000).date().isoformat(), x[2]) for x in b] if isinstance(b, list) else b
            f.write(json.dumps({"t": t, "kraken_last_row": last, "kraken_ticker_rel": tick, "bitfinex_newest": bl}) + "\n")
            f.flush()
            time.sleep(10)


if __name__ == "__main__":
    main(sys.argv[1])
