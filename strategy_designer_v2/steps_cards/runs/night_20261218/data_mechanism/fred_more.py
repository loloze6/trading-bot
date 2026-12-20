"""Stage (d), series #11: the dollar, US rates, the Nasdaq (FRED) (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: FRED's csv of each series (no key): first and last day, the days without a value.
Quality, the check fixed before reading: **revision**, the values as published at the time against today's: ALFRED
(FRED's archive of past publications) gives each series as it stood on 2022-01-03; on every day of 2016-2021 both hold,
the values must be equal (to 1e-9 relative); a series with changed values is not point in time as FRED serves it today
(a backtest would read corrections nobody had then) and must be read from its vintages.
Series: DTWEXBGS (the broad dollar index), DGS10 (the 10-year Treasury yield), DGS2 (2-year), DFF (the Fed funds
rate), NASDAQCOM (the Nasdaq composite); SP500 and VIXCLS as the reference already in use.

  python3 -I .../fred_more.py      -> fred_more.json   (public endpoints, no key)
Why this cannot leak: it compares two records of past days; no decision reads it.
"""
import csv
import io
import json
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = ["DTWEXBGS", "DGS10", "DGS2", "DFF", "NASDAQCOM", "SP500", "VIXCLS"]


def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Python-urllib/3"}),
                                        timeout=90) as r:
                return r.read().decode()
        except Exception:
            time.sleep(5 * (k + 1))
    raise RuntimeError(url)


def parse(body):
    rows = list(csv.reader(io.StringIO(body)))
    return {r[0]: float(r[1]) for r in rows[1:] if len(r) > 1 and r[1] not in ("", ".")}


def main():
    res = {}
    for s in SERIES:
        now = parse(get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}"))
        then = parse(get(f"https://alfred.stlouisfed.org/graph/alfredgraph.csv?id={s}&vintage_date=2022-01-03"))
        days = sorted(d for d in then if d in now and "2016-01-01" <= d <= "2021-12-31")
        changed = [d for d in days if abs(now[d] - then[d]) > 1e-9 * max(1, abs(now[d]))]
        res[s] = {"first": min(now), "last": max(now), "values": len(now), "vintage_first": min(then) if then else None,
                  "days_2016_2021_both": len(days), "changed": len(changed),
                  "changed_sample": [(d, then[d], now[d]) for d in changed[:3]]}
        print(s, res[s], flush=True)
        time.sleep(2)
    (HERE / "fred_more.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
