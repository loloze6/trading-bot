"""Card #20, dollars parked in crypto (stablecoins in circulation) (session D, 2026-12-21; record:
runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  T1 revisions: DefiLlama's total of dollar stablecoins in circulation (stablecoins.llama.fi/stablecoincharts/all,
     totalCirculatingUSD.peggedUSD) as saved by session C on 2026-12-18 (runs/night_20261218/data_mechanism/
     stablecoins_usd_vintage_20261218.csv) against a new call: a day revised when the two differ by more than 0.01 %;
     counted by year, with the largest change.
  T2 coverage: first and last day, days missing between them.
  T3 a second source: Coin Metrics' free supply of USDT and USDC (SplyCur, daily): their sum as a share of DefiLlama's
     total, by year (median); and the correlation of the 30-day changes (log) of the two, 2019 on.
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c20_stablecoins.json.
  python3 -I .../c20_stablecoins.py"""
import csv, json, math, urllib.request, datetime as dt, statistics as st
from pathlib import Path
HERE = Path(__file__).resolve().parent
VINT = HERE.parent / "night_20261218/data_mechanism/stablecoins_usd_vintage_20261218.csv"
get = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
old = {r["day"]: float(r["pegged_usd_circulating"]) for r in csv.DictReader(open(VINT))}
new = {}
for x in get("https://stablecoins.llama.fi/stablecoincharts/all"):
    v = (x.get("totalCirculatingUSD") or {}).get("peggedUSD")
    if v is not None:
        new[dt.datetime.utcfromtimestamp(int(x["date"])).date().isoformat()] = float(v)
common = sorted(set(old) & set(new))
ch = [d for d in common if abs(new[d] - old[d]) > 1e-4 * abs(old[d])]
by_year = {}
for d in ch:
    by_year[d[:4]] = by_year.get(d[:4], 0) + 1
days = sorted(new)
full = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days + 1
cm = {}
for a in ("usdt", "usdc"):
    nxt = f"https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets={a}&metrics=SplyCur&frequency=1d&start_time=2017-11-29&page_size=10000"
    while nxt:
        r = get(nxt)
        for x in r["data"]:
            if x.get("SplyCur") is not None:
                cm.setdefault(x["time"][:10], 0.0)
                cm[x["time"][:10]] += float(x["SplyCur"])
        nxt = r.get("next_page_url")
both = sorted(set(cm) & set(new))
share = {}
for d in both:
    share.setdefault(d[:4], []).append(cm[d] / new[d])
pairs = [(math.log(new[d] / new[p]), math.log(cm[d] / cm[p])) for d, p in zip(both[30:], both[:-30]) if d >= "2019" and new[p] > 0 and cm[p] > 0]
xs, ys = zip(*pairs)
mx, my = st.mean(xs), st.mean(ys)
corr = sum((a - mx) * (b - my) for a, b in pairs) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
out = {"asked_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "first": days[0], "last": days[-1], "days": len(days),
       "missing": full - len(days), "rev_compared": len(common), "rev_changed": len(ch), "rev_changed_by_year": by_year,
       "rev_largest": max((abs(new[d] - old[d]) / old[d] for d in ch), default=0.0),
       "rev_examples": [(d, old[d], new[d]) for d in ch[:5]],
       "cm_share_median_by_year": {y: round(st.median(v), 3) for y, v in share.items()},
       "cm_30d_change_correlation_2019_on": round(corr, 3), "cm_pairs": len(pairs)}
(HERE / "c20_stablecoins.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
