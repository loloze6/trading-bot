"""Is public attention (Wikipedia views, the article and its redirects summed) rewritten after publication?
(session D, 2026-12-20; record: runs/D1220_DATA_CARDS_RUN.md.) The stored history (fetched 2026-12-18) against a new
fetch of the same 8 coins made 2026-12-20 23:16 to 23:45 UTC with the same tool into a scratch folder.
  python3 -I .../wiki_revisions.py NEW_DIR
The rule, fixed before: a day is revised when the stored and the new count differ at all (they are integers); per coin
the days compared, the days changed, the largest relative change, and the days of change by year.
Why this cannot leak: it compares two fetches after the fact; no decision reads it.
Writes wiki_revisions.json beside this script."""
import csv, json, sys, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
out = {}
for c in ["BTC", "ETH", "LTC", "DOGE", "XRP", "BCH", "FIL", "ALGO"]:
    old = {r["date"]: float(r["wiki_views"]) for r in csv.DictReader(open(LOCAL / f"wikipedia_{c}USD_views_1d.csv"))}
    new = {r["date"]: float(r["wiki_views"]) for r in csv.DictReader(open(Path(sys.argv[1]) / f"wikipedia_{c}USD_views_1d.csv"))}
    common = sorted(set(old) & set(new))
    ch = [d for d in common if old[d] != new[d]]
    rel = max((abs(new[d] - old[d]) / max(old[d], 1) for d in ch), default=0.0)
    out[c] = {"days_compared": len(common), "days_changed": len(ch), "largest_relative_change": round(rel, 4),
              "changed_by_year": dict(sorted(collections.Counter(d[:4] for d in ch).items())),
              "examples": [(d, old[d], new[d]) for d in ch[:3]]}
(HERE / "wiki_revisions.json").write_text(json.dumps(out, indent=1))
for c, v in out.items():
    print(c, v["days_compared"], v["days_changed"], v["largest_relative_change"], v["changed_by_year"], v["examples"])
