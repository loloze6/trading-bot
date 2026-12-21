"""Card #22, the crowd's mood (an index of fear and greed) (session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  G1 coverage: the stored file (trading-bot/local_data/fear_greed_daily.csv): first and last day, days missing.
  G2 revisions: stored against a new call of alternative.me (api.alternative.me/fng/?limit=0): a day revised when the
     values differ.
  G3 refresh: at the call, the newest day served and the source's own `time_until_update`.
  G4 a second source: CoinMarketCap's index (api.coinmarketcap.com/data-api/v3/fear-greed/chart), on the common days:
     the correlation of the two values, their mean difference, and how often both fall in the same third (0-33, 34-66,
     67-100); the two say the same when the correlation is at least 0.8.
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c22_mood.json.
  python3 -I .../c22_mood.py"""
import csv, json, statistics as st, urllib.request, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
get = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read())
stored = {r["timestamp"][:10]: int(r["fear_greed"]) for r in csv.DictReader(open(LOCAL / "fear_greed_daily.csv"))}
a = get("https://api.alternative.me/fng/?limit=0&format=json")
new = {dt.datetime.utcfromtimestamp(int(x["timestamp"])).date().isoformat(): int(x["value"]) for x in a["data"]}
common = sorted(set(stored) & set(new))
days = sorted(stored)
full = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days + 1
c = get("https://api.coinmarketcap.com/data-api/v3/fear-greed/chart?start=1367107200&end=1897000000")["data"]["dataList"]
cmc = {dt.datetime.utcfromtimestamp(int(x["timestamp"])).date().isoformat(): int(x["score"]) for x in c}
both = sorted(set(new) & set(cmc))
x = [new[d] for d in both]; y = [cmc[d] for d in both]
mx, my = st.mean(x), st.mean(y)
corr = sum((p - mx) * (q - my) for p, q in zip(x, y)) / (sum((p - mx) ** 2 for p in x) * sum((q - my) ** 2 for q in y)) ** 0.5
third = lambda v: 0 if v <= 33 else (1 if v <= 66 else 2)
out = {"asked_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "first": days[0], "last": days[-1], "days": len(days),
       "missing": full - len(days), "missing_list": [str(dt.date.fromisoformat(days[0]) + dt.timedelta(i)) for i in range(full) if str(dt.date.fromisoformat(days[0]) + dt.timedelta(i)) not in stored],
       "rev_compared": len(common), "rev_changed": sum(1 for d in common if stored[d] != new[d]),
       "newest_served": max(new), "time_until_update_s": a.get("metadata", {}).get("time_until_update") or a["data"][0].get("time_until_update"),
       "cmc_first": min(cmc), "common_days": len(both), "correlation": round(corr, 3), "mean_diff_alt_minus_cmc": round(mx - my, 2),
       "same_third": round(sum(1 for p, q in zip(x, y) if third(p) == third(q)) / len(both), 3)}
(HERE / "c22_mood.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
