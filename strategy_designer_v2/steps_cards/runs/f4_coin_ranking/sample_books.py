"""F4 coin ranking, input 1: order-book snapshots of every Kraken Futures perpetual (PF_*), public endpoint, no key.
Each round takes one snapshot of every coin; rounds are spaced by --interval minutes. Appends to books.jsonl.gz
(one line per coin per round: time, first 60 levels per side, best prices). Resumable: run again for more rounds.

  python3 sample_books.py --rounds 5 --interval 25
"""
import argparse, gzip, json, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "research-client"}
LEVELS = 60


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.loads(r.read())
        except Exception as e:
            err = e
            time.sleep(1.5 * (i + 1))
    return {"error": str(err)}


def snap(sym):
    t0 = datetime.now(timezone.utc).isoformat()
    d = get(f"https://futures.kraken.com/derivatives/api/v3/orderbook?symbol={sym}")
    if "orderBook" not in d:
        return {"symbol": sym, "t": t0, "error": d.get("error", str(d)[:100])}
    ob = d["orderBook"]
    bids = sorted(ob.get("bids", []), key=lambda x: -x[0])[:LEVELS]
    asks = sorted(ob.get("asks", []), key=lambda x: x[0])[:LEVELS]
    return {"symbol": sym, "t": t0, "bids": bids, "asks": asks}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rounds", type=int, default=1)
    ap.add_argument("--interval", type=float, default=25)
    ap.add_argument("--only", help="file with one symbol per line (default: every tradeable PF_*)")
    ap.add_argument("--out", default="books.jsonl.gz")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    inst = get("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"]
    syms = sorted(i["symbol"] for i in inst if i["symbol"].startswith("PF_") and i.get("tradeable"))
    if a.only:
        syms = [x.strip() for x in open(a.only) if x.strip()]
    for r in range(a.rounds):
        start = time.time()
        with ThreadPoolExecutor(a.workers) as ex:
            rows = list(ex.map(snap, syms))
        with gzip.open(HERE / a.out, "at") as f:
            for row in rows:
                f.write(json.dumps(row, separators=(",", ":")) + "\n")
        print(datetime.now(timezone.utc).isoformat(), "round", r, "coins", len(rows), "errors", sum("error" in x for x in rows), flush=True)
        if r < a.rounds - 1:
            time.sleep(max(0, a.interval * 60 - (time.time() - start)))


if __name__ == "__main__":
    main()
