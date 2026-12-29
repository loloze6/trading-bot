"""The records the live file was made on (session E, 2026-12-20; the operator's option B, "remain on b").

The live portfolio file (`trading-bot/portfolios/v8_24coins/portfolio.json`, made 2026-12-08, commit `498e2eb7722`;
the host trades it since 2026-12-09) was measured on v8's records as they were that day. One record has changed since:
001-01.a1.c1 high-rsi-trend-continuation 1d's common record, rerun on 2026-12-15 (`6d3e53f3110`) with the RSI
component's fix. The live file stays (option B); the tests that check the code against the live file's numbers read
that record as it was, from `fixtures/live_file_records/` (laid out as under `04_backtest/`; made by
`fixtures/make_live_file_records.py` from git), so they test the code, unchanged, on the records the file was made on.
Nothing outside these tests reads it.

**One rule:** while `pinned()` is open, a record folder the fixture holds is read from the fixture, by both readers of
a record's chart file: the live book's (`live_preparation/coin_choice/helper/backtest.py`, `book_days`) and combine's
(`orchestration/combine/helper/boxes.py`, `coin_days`, used by the sizing frames). Every other record is read as today, and none is asked to be complete by today's rule (common/completeness.py): the
live file was measured on them as they were, holes included.

    with live_file_records.pinned():
        book = portfolio_book.Book(538.0)          # v8's book as the live file was measured

Why this cannot leak: past records only; it chooses nothing.
"""
import sys
from contextlib import contextmanager
from pathlib import Path

COMMON = Path(__file__).resolve().parent
STEPS = COMMON.parent
RECORDS = STEPS / "04_backtest"
FIXTURE = COMMON / "fixtures" / "live_file_records"
for _p in (STEPS.parents[1] / "live_preparation/coin_choice/helper", STEPS / "orchestration/combine/helper", COMMON):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))


def folder(record):
    """The folder a record is read from while pinned: the fixture's copy when it holds one, else the record itself."""
    try:
        f = FIXTURE / Path(record).resolve().relative_to(RECORDS)
    except ValueError:
        return record
    return f if (f / "chart_bars.csv.gz").exists() else record


@contextmanager
def pinned():
    import backtest as bt
    import boxes as bx
    import completeness as cp
    book_days, coin_days, usable, require = bt.book_days, bx.coin_days, bt.usable, cp.require
    bt.usable, cp.require = lambda d: (d / "chart_bars.csv.gz").exists(), lambda *a, **k: None
    bt.book_days = lambda record, coins: book_days(folder(record), coins)
    bx.coin_days = lambda record: coin_days(folder(record))
    try:
        yield
    finally:
        bt.book_days, bx.coin_days, bt.usable, cp.require = book_days, coin_days, usable, require
