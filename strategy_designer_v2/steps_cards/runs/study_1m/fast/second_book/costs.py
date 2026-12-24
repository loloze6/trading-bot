"""What a trade costs on Kraken Futures for the listed indices, metals and energies: public order books, no key, no order.   /root/venv/bin/python -W ignore second_book/costs.py sample HOURS | funding | table
  sample: every 2 minutes in the first 20, then every 10: the average price paid beyond the middle for 250 and 2,500 USD, walking the whole book, both sides averaged (sample_depth.py's way), fee apart -> depth.jsonl
  funding: hourly rates to 2026-08-31 -> funding.json (a year, as a share; days of history)          table: medians by hour of the day and kind of day -> costs.json
PF_SPXUSD is NOT used: it is taken for a coin of that name, not the S&P 500. S&P 500 = SPYX; Nasdaq 100 = the cheaper of QQQX and US100."""
import json, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; F = H / "depth.jsonl"; U = "https://futures.kraken.com/derivatives/api/v3/"
M = {"SPY": ["SPYX"], "QQQ": ["QQQX", "US100"], "GLD": ["XAU"], "SLV": ["XAG"], "CPER": ["XCU"], "USO": ["WTIOIL"], "BNO": ["BRENTOIL"], "UNG": ["NATGAS"]}; SIZES = (250, 2500); FEE = 5.
get = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(U + u, headers={"User-Agent": "research-client"}), timeout=20).read())
def walk(levels, usd, mid):
    left, qty = usd, 0.
    for p, q in levels:
        take = min(left, p * q); qty += take / p; left -= take
        if left <= 1e-9: return abs(usd / qty / mid - 1) * 1e4
def one(s):
    o = get(f"orderbook?symbol=PF_{s}USD")["orderBook"]; b, a = sorted(o["bids"], key=lambda x: -x[0]), sorted(o["asks"], key=lambda x: x[0]); mid = (b[0][0] + a[0][0]) / 2; r = []
    for z in SIZES: x, y = walk(b, z, mid), walk(a, z, mid); r.append(None if x is None or y is None else round((x + y) / 2, 2))
    return r
def sample(hours):
    t0 = time.time()
    while time.time() - t0 < hours * 3600:
        t = time.time(); row = {"t": datetime.now(timezone.utc).isoformat()[:19]}
        for s in sum(M.values(), []):
            try: row[s] = one(s)
            except Exception as e: row[s] = type(e).__name__
        with F.open("a") as g: g.write(json.dumps(row) + "\n")
        time.sleep(max(0, (120 if time.time() - t0 < 1200 else 600) - time.time() + t))
def funding():
    """Median day's funding a year less the bill rate of the same days, to 2026-08-31; under 30 days of history: the middle of the others."""
    import pandas as pd; bill = pd.read_pickle(Path.home() / "second_book/final/raw.pkl")["%5EIRX"].close / 100; out = {}
    for m, L in M.items():
        for s in L:
            d = pd.DataFrame(get(f"historical-funding-rates?symbol=PF_{s}USD")["rates"]); d.index = pd.to_datetime(d.timestamp).dt.tz_localize(None); d = d[:"2026-08-31 23:59"].relativeFundingRate.astype(float); g = d.groupby(d.index.normalize()).agg(["sum", "size"]); g = g[g["size"] == 24]["sum"] * 365
            out[s] = {"days": len(g), "funding a year": round(float(g.median()), 4) if len(g) else None, "mean": round(float(g.mean()), 4) if len(g) else None, "bill": round(float(bill.reindex(g.index).ffill().mean()), 4) if len(g) else None}
    for v in out.values(): v["less the bill"] = round(v["funding a year"] - v["bill"], 4) if v["days"] >= 30 else None
    mid = float(np.median([v["less the bill"] for v in out.values() if v["less the bill"] is not None]))
    for v in out.values(): v["used"] = v["less the bill"] if v["less the bill"] is not None else round(mid, 4)
    (H / "funding.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, v) for k, v in out.items()]
def table():
    """Medians of the samples: all, and by part of the day (New York's session 14:30 to 21:00 UTC, on a day it is open)."""
    R = [json.loads(l) for l in F.read_text().splitlines()]; HALF = {"2026-12-24": 18}; SHUT = {"2026-12-25", "2027-01-01"}; out = {"samples": len(R), "from": R[0]["t"], "to": R[-1]["t"]}
    def kind(t): d = datetime.fromisoformat(t); h = d.hour + d.minute / 60; return "New York open" if d.weekday() < 5 and t[:10] not in SHUT and 14.5 <= h < HALF.get(t[:10], 21) else "New York shut"
    for m, L in M.items():
        for s in L: out[s] = {"market": m} | {k: [round(float(np.median(v)), 2) if (v := [r[s][i] for r in R if isinstance(r[s], list) and r[s][i] is not None and (k == "all" or kind(r["t"]) == k)]) else None for i in (0, 1)] + [sum(isinstance(r[s], list) and (k == "all" or kind(r["t"]) == k) for r in R)] for k in ("all", "New York open", "New York shut")}
    out["cost a side, bps, fee in, 250 and 2,500 USD"] = {m: [round(FEE + min(out[s]["all"][i] for s in L), 2) for i in (0, 1)] for m, L in M.items()}; (H / "costs.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, v) for k, v in out.items()]
if __name__ == "__main__": {"sample": lambda: sample(float(sys.argv[2])), "funding": funding, "table": table}[sys.argv[1]]()
