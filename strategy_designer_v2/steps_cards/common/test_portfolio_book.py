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
