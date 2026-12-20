"""The records the live file was made on (session E, 2026-12-20; the operator's option B, "remain on b"): the one
record that changed since, 001-01.a1.c1 high-rsi-trend-continuation 1d's common record, as it was at the live file's
commit (`498e2eb7722`, the same blob until its rerun of 2026-12-15, `6d3e53f3110`), in its smallest form: the columns the
book reads (live_preparation/coin_choice/helper/backtest.py, `book_days`: coin, window, timestamp, close, position,
value), the rows of the live file's coins, every value copied as its exact text from the file in git (no number is
re-written), gzip without a time stamp (the same bytes each time it is made).

  VENV_PYTHON common/fixtures/make_live_file_records.py     (from steps_cards/; writes the fixture beside this file)

Why this cannot leak: a past record copied as it was; it decides nothing.
"""
import csv, gzip, io, json, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
COMMIT = "498e2eb7722"          # the live file's commit (trading-bot/portfolios/v8_24coins/portfolio.json)
RUN, RID = "paying_rerun_run", "001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d"
SRC = f"strategy_designer_v2/steps_cards/04_backtest/{RUN}/common/backtests/{RID}/chart_bars.csv.gz"
COLUMNS = ["coin", "window", "timestamp", "close", "position", "value"]
OUT = HERE / "live_file_records" / RUN / "common" / "backtests" / RID / "chart_bars.csv.gz"   # laid out as under 04_backtest/


def main():
    live = json.loads(subprocess.run(["git", "show", f"{COMMIT}:trading-bot/portfolios/v8_24coins/portfolio.json"],
                                     cwd=REPO, capture_output=True, check=True).stdout)
    coins = set(live["coins"])
    raw = subprocess.run(["git", "show", f"{COMMIT}:{SRC}"], cwd=REPO, capture_output=True, check=True).stdout
    rows = csv.reader(io.StringIO(gzip.decompress(raw).decode()))
    head = next(rows)
    keep = [head.index(c) for c in COLUMNS]
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(COLUMNS)
    n = 0
    for r in rows:
        if r[0] in coins:
            w.writerow([r[i] for i in keep])
            n += 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(gzip.compress(out.getvalue().encode(), mtime=0))
    print(f"{OUT.relative_to(REPO)}: {n} rows, {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(HERE.parent))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
