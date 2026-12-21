"""The records the live file was made on (live_file_records.py): only a record the fixture holds is redirected, only
while pinned; the fixture is the record of the live file's commit, cut to the book's columns, its text unchanged."""
import csv, gzip, io, subprocess

import live_file_records as L

R001 = ("paying_rerun_run/common/backtests/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample."
        "c1_high-rsi-trend-continuation_1d")


def test_only_the_fixture_s_record_is_redirected_and_only_while_pinned():
    import backtest as bt
    import boxes as bx
    today = (bt.book_days, bx.coin_days)
    assert L.folder(L.RECORDS / R001) == L.FIXTURE / R001
    other = L.RECORDS / "paying_rerun_run/common/backtests/some_other_book_1d"
    assert L.folder(other) == other
    with L.pinned():
        assert (bt.book_days, bx.coin_days) != today
    assert (bt.book_days, bx.coin_days) == today


def test_the_fixture_is_the_live_file_s_record_cut_to_the_book_s_columns():
    src = f"strategy_designer_v2/steps_cards/04_backtest/{R001}/chart_bars.csv.gz"
    raw = subprocess.run(["git", "show", f"498e2eb7722:{src}"], cwd=L.STEPS, capture_output=True, check=True).stdout
    old = list(csv.DictReader(io.StringIO(gzip.decompress(raw).decode())))
    new = list(csv.DictReader(io.StringIO(gzip.decompress((L.FIXTURE / R001 / "chart_bars.csv.gz").read_bytes()).decode())))
    cols = ["coin", "window", "timestamp", "close", "position", "value"]
    coins = {r["coin"] for r in new}
    assert len(coins) == 19 and [{c: r[c] for c in cols} for r in old if r["coin"] in coins] == new
