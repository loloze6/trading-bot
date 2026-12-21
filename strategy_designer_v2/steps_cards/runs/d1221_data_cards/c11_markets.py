"""Cards #11 to #13: US stocks, the fear priced in US stock options, the dollar (session D, 2026-12-21; record:
runs/D1221_DATA_CARDS_RUN.md). Stored: trading-bot/local_data/fred_SP500_1d.csv, fred_VIXCLS_1d.csv (fetched
2026-12-17); new calls of FRED (SP500, VIXCLS, NASDAQCOM, DTWEXBGS) and Cboe's own VIX history, in CACHE_DIR.
THE RULES (fixed before measuring):
  M1 coverage: first and last day, Monday-to-Friday days without a value between them.
  M2 revisions: stored against the new FRED call: revised when they differ by more than 1e-9.
  M3 a second source for the VIX: Cboe's own daily close against FRED's: agree within 0.005 point; good when at least
     99 % of common days agree.
  M4 freshness: the newest day each source serves at the moment of the call.
Why this cannot leak: it compares histories after the fact; no decision reads it. Writes c11_markets.json.
  python3 -I .../c11_markets.py CACHE_DIR"""
import csv, json, sys, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"


def fred(path):
    d = {}
    if not path.exists():
        return d
    for r in csv.reader(open(path)):
        if r and r[0][:2] in ("19", "20") and len(r) > 1 and r[1] not in (".", ""):
            d[r[0]] = float(r[1])
    return d


def weekdays_missing(days):
    s = sorted(days)
    a, b = dt.date.fromisoformat(s[0]), dt.date.fromisoformat(s[-1])
    have = set(s)
    return sum(1 for i in range((b - a).days + 1) if (a + dt.timedelta(i)).weekday() < 5 and str(a + dt.timedelta(i)) not in have)


def main(cache):
    out = {}
    for name, fid, col in (("sp500", "SP500", "sp500"), ("vix", "VIXCLS", "vix")):
        stored = {r["date"]: float(r[col]) for r in csv.DictReader(open(LOCAL / f"fred_{fid}_1d.csv"))}
        new = fred(cache / f"fred_{fid}.csv")
        common = set(stored) & set(new)
        out[name] = {"stored_first": min(stored), "stored_last": max(stored), "stored_days": len(stored),
                     "weekdays_missing": weekdays_missing(stored), "fred_newest": max(new) if new else None,
                     "rev_compared": len(common), "rev_changed": sum(1 for d in common if abs(stored[d] - new[d]) > 1e-9),
                     "rev_examples": [(d, stored[d], new[d]) for d in sorted(common) if abs(stored[d] - new[d]) > 1e-9][:5]}
    cb = {}
    for r in csv.DictReader(open(cache / "cboe_vix.csv")):
        m, d, y = r["DATE"].split("/")
        cb[f"{y}-{m}-{d}"] = float(r["CLOSE"])
    fv = fred(cache / "fred_VIXCLS.csv")
    common = [d for d in fv if d in cb and d >= "2016-01-01"]
    out["vix"].update({"cboe_first": min(cb), "cboe_newest": max(cb), "cboe_common_days_2016_on": len(common),
                       "cboe_agree_0005": sum(1 for d in common if abs(cb[d] - fv[d]) <= 0.005),
                       "cboe_largest_gap": max(abs(cb[d] - fv[d]) for d in common)})
    for name, fid in (("nasdaq", "NASDAQCOM"), ("dollar", "DTWEXBGS")):
        new = fred(cache / f"fred_{fid}.csv")
        out[name] = ({"fred_first": min(new), "fred_newest": max(new), "days": len(new), "weekdays_missing": weekdays_missing(new)}
                     if new else {"not_measured": "FRED refused this host (403) at the call"})
    (HERE / "c11_markets.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
