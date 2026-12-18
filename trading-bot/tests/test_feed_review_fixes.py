"""Four defects of the feed mechanism found by the review of 2026-12-18 (session C,
strategy_designer_v2/steps_cards/common/extra_series.md, section 4; its strict-xfail cases adapted here), fixed on the
other coins' branch as separate items for the operator's approval:
  D1 a per-coin feed with no rows for a coin took another coin's rows: each feed declares its scope (FEED_SCOPE)
  D3 bars.csv rounded every column to 6 decimals: the registered feeds' columns are kept at full precision
  D4 the manifest identified the price data only: per feed, its source and the hash of the rows the run attached
  D7 a per-bar feed after its last row was repeated in a backtest (empty live): empty in both
"""
import numpy as np
import pandas as pd
import pytest

from data.data_manager import DataManager
from data.feed_registry import FEED_REGISTRY, FEED_SCOPE, RESERVED_FEED_REGISTRY


class _TwoCoins:
    exchange_id = "binance"

    def __init__(self):
        self.data = {"AAAUSD": pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"),
                                             "x": [1.0, 2.0, 3.0, 4.0, 5.0]}),
                     "BBBUSD": pd.DataFrame(columns=["timestamp", "x"])}

    def get_data(self, symbol=None):
        return self.data if symbol is None else self.data.get(symbol, pd.DataFrame())

    def cache_key(self, symbol=None):
        return f"t_{symbol}"


BARS = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"), "open": 1.0, "high": 1.0,
                     "low": 1.0, "close": 1.0, "volume": 1.0})


def test_d1_every_feed_declares_its_scope():
    assert set(FEED_SCOPE) == set(FEED_REGISTRY) | set(RESERVED_FEED_REGISTRY)
    assert set(FEED_SCOPE.values()) <= {"per coin", "market-wide"}
    assert FEED_SCOPE["fear_greed"] == "market-wide" and FEED_SCOPE["funding_rate"] == "per coin"


def test_d1_a_coin_without_rows_never_gets_another_coins_rows():
    dm = DataManager(["AAAUSD", "BBBUSD"], interval_seconds=86400, mode="backtest")
    dm.register_feed("x", _TwoCoins(), window_seconds=0, agg="last", fill="carry_forward", scope="per coin")
    assert dm._premerge_aux_feeds("BBBUSD", BARS)["x"].isna().all()
    assert list(dm._premerge_aux_feeds("AAAUSD", BARS)["x"]) == [1.0, 2.0, 3.0, 4.0, 5.0]


def test_d1_a_market_wide_feed_and_an_undeclared_one_read_the_one_series_as_before():
    for scope in ("market-wide", None):
        dm = DataManager(["BBBUSD"], interval_seconds=86400, mode="backtest")
        dm.register_feed("x", _TwoCoins(), window_seconds=0, agg="last", fill="carry_forward", scope=scope)
        assert list(dm._premerge_aux_feeds("BBBUSD", BARS)["x"]) == [1.0, 2.0, 3.0, 4.0, 5.0]
    with pytest.raises(ValueError):
        DataManager(["X"], interval_seconds=86400, mode="backtest").register_feed(
            "x", _TwoCoins(), window_seconds=0, scope="some coins")


def test_d3_the_record_keeps_a_feeds_value_and_rounds_the_rest_as_before(tmp_path):
    from reporting.run_artifact import write_bars_csv
    df = pd.DataFrame({"timestamp": ["2024-01-01"], "close": [1.123456789], "funding_rate": [1.25e-5]})
    write_bars_csv(tmp_path, df, full_precision=["funding_rate"])
    back = pd.read_csv(tmp_path / "bars.csv")
    assert abs(back["funding_rate"].iloc[0] - 1.25e-5) < 1e-12 and back["close"].iloc[0] == 1.123457
    write_bars_csv(tmp_path, df)                                     # no feed: the file as before
    assert (tmp_path / "bars.csv").read_text() == df.round(6).to_csv(index=False)


def test_d4_the_feed_hash_tells_two_feed_files_apart():
    from reporting.run_artifact import feed_data_sha256
    a = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=3, freq="D"), "funding_rate": [1e-5, 2e-5, 3e-5]})
    b = a.assign(funding_rate=[9e-5, 9e-5, 9e-5])
    assert feed_data_sha256(a, ["funding_rate"]) != feed_data_sha256(b, ["funding_rate"])
    assert feed_data_sha256(a, ["funding_rate"]) == feed_data_sha256(a.copy(), ["funding_rate"])


def test_d7_a_per_bar_feed_after_its_last_row_is_empty_in_a_backtest_as_live():
    class Short(_TwoCoins):
        def __init__(self):
            self.data = {"AAAUSD": pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=3, freq="D"),
                                                 "x": [1.0, 2.0, 3.0]})}
    for fill, want in (("none", [1.0, 2.0, 3.0, np.nan, np.nan]), ("carry_forward", [1.0, 2.0, 3.0, 3.0, 3.0])):
        dm = DataManager(["AAAUSD"], interval_seconds=86400, mode="backtest")
        dm.register_feed("x", Short(), window_seconds=86400, agg="last", fill=fill, scope="per coin")
        got = list(dm._premerge_aux_feeds("AAAUSD", BARS)["x"])
        assert np.allclose(got, want, equal_nan=True), (fill, got)
