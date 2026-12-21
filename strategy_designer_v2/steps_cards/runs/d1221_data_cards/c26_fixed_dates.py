"""Card #26, dates fixed by rule (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  X1 options and futures expiries: Deribit's expired BTC futures (`get_instruments?currency=BTC&kind=future&expired=true`)
     and options: the weekday and UTC hour of each expiration; the rule "Fridays 08:00 UTC; the month's and quarter's
     last Friday" holds when every expiration is a Friday at 08:00.
  X2 halvings: bitcoin's blocks 420,000, 630,000 and 840,000 (every 210,000 blocks the reward halves) from mempool.space
     (block height -> hash -> time): their UTC time.
Why this cannot leak: it reads past records after the fact; no decision reads it. Writes c26_fixed_dates.json.
  python3 -I .../c26_fixed_dates.py"""
import json, time, urllib.request, datetime as dt, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
get = lambda u, raw=False: (lambda b: b.decode() if raw else json.loads(b))(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
out = {}
for kind in ("future", "option"):
    r = get(f"https://www.deribit.com/api/v2/public/get_instruments?currency=BTC&kind={kind}&expired=true")["result"]
    exp = sorted({x["expiration_timestamp"] for x in r})
    ts = [dt.datetime.utcfromtimestamp(e / 1000) for e in exp]
    out[kind] = {"expirations": len(ts), "first": str(ts[0]) if ts else None, "last": str(ts[-1]) if ts else None,
                 "weekday_hour": dict(collections.Counter(f"{t.strftime('%a')} {t.hour:02d}:{t.minute:02d}" for t in ts))}
    time.sleep(0.5)
out["halvings"] = {}
for h in (420000, 630000, 840000):
    hsh = get(f"https://mempool.space/api/block-height/{h}", raw=True).strip()
    b = get(f"https://mempool.space/api/block/{hsh}")
    out["halvings"][h] = str(dt.datetime.utcfromtimestamp(b["timestamp"]))
    time.sleep(0.5)
(HERE / "c26_fixed_dates.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
