"""The live portfolio's arithmetic reproduces the reference daily file and the file's worst fall at the factors, on the
records the live file was made on (`live_file_records.py`; the operator's option B, 2026-12-20)."""
import pandas as pd
import pytest

import live_file_records
import portfolio_book as pb


@pytest.fixture(scope="module")
def book():
    with live_file_records.pinned():
        return pb.Book(538.0)


def test_reproduces_the_reference_daily_return(book):
    ref = pd.read_csv(pb.DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    base = book.daily()
    j = ref.index.intersection(base.index)
    assert len(j) == len(ref) == 3864
    assert float((base[j] - ref[j]).abs().max()) < 1e-8


def test_reproduces_the_files_worst_fall_at_the_factors(book):
    assert round(book.factors_fall(), 4) == 0.2138


def test_the_days_a_test_keeps_are_the_book_s_own(book):
    """coin_days: one row per day and coin, at the version's size; the gain is the records' own, summed over its strategies."""
    k = book.coin_days()
    one = k.index[len(k) // 2]
    w = pd.Series(book.weights).reindex(book.R.columns).fillna(0.0)
    m = book.m[book.R.index.get_loc(one)]
    assert list(k.columns) == ["gain", "position", "traded"] and k.index.is_unique
    assert abs(k.gain[one] - float((book.R.loc[one].fillna(0) * w).sum() * m)) < 1e-6
