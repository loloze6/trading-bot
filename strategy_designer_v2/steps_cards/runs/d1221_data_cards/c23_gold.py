"""Card #23, the price of gold (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  A1 coverage of the stored daily bars of tokenised gold on Kraken (trading-bot/local_data/kraken_PAXGUSD_1d.csv):
     first and last day, days missing, days with fewer than 10 trades (thin).
  A2 a second source: Bitfinex's tokenised gold (XAUT, `api-pub.bitfinex.com/v2/candles/trade:1D:tXAUT:USD/hist`),
     daily closes against PAXG's on Kraken: the median absolute gap and the share of days beyond 2 %; a close stand-in
     when the median gap is below 0.5 % and fewer than 1 % of days are beyond 2 %.
Gold itself: the LBMA's prices refused this host (403); FRED's gold series discontinued; Yahoo refused (429).
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c23_gold.json.
  python3 -I .../c23_gold.py"""
import csv, json, statistics as st, urllib.request, datetime as dt, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
rows = list(csv.DictReader(open(LOCAL / "kraken_PAXGUSD_1d.csv")))
k = {r["timestamp"][:10]: float(r["close"]) for r in rows}
days = sorted(k)
full = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days + 1
thin = sum(1 for r in rows if float(r["number_of_trades"] or 0) < 10)
b, start = {}, 1546300800000
for i in range(5):
    r = json.loads(urllib.request.urlopen(urllib.request.Request(
        f"https://api-pub.bitfinex.com/v2/candles/trade:1D:tXAUT:USD/hist?sort=1&limit=10000&start={start}",
        headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
    if not r:
        break
    for x in r:
        b[dt.datetime.utcfromtimestamp(x[0] / 1000).date().isoformat()] = float(x[2])
    start = r[-1][0] + 1
    time.sleep(1)
    if len(r) < 10000:
        break
both = sorted(set(k) & set(b))
gaps = [abs(b[d] / k[d] - 1) for d in both]
by_year = {}
for d, g in zip(both, gaps):
    by_year.setdefault(d[:4], []).append(g)
out = {"kraken_first": days[0], "kraken_last": days[-1], "kraken_days": len(days), "kraken_missing": full - len(days),
       "kraken_thin_days_under_10_trades": thin, "xaut_first": min(b) if b else None, "common_days": len(both),
       "median_gap_pct": round(100 * st.median(gaps), 3), "share_beyond_2pct": round(sum(g > 0.02 for g in gaps) / len(gaps), 4),
       "median_gap_pct_by_year": {y: round(100 * st.median(v), 3) for y, v in by_year.items()}}
(HERE / "c23_gold.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
