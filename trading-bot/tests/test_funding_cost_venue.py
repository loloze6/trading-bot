"""Funding as a cost on the venue's own funding file, any bar size (2026-12-17, the data map; record
strategy_designer_v2/steps_cards/runs/NIGHT_20261217_DATA_MAP_RUN.md, improvement 2).

The rule: a bar [T, T + bar) is charged, at its close, the funding rates in force over it (a row's rate holds from its
stamp to the next row's; per the feed's interval), read from the local file the funding feed reads, inside its
coverage. Off unless cost_model.yaml's perp.funding.modeled is true."""
import os

import pandas as pd
import pytest

from data.feed_registry import FundingAccrual, build_funding_accrual, funding_venue

H = 3600 * 10**9
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "local_data")


def _acc(stamps, rates_per_hour):
    ns = [pd.Timestamp(s).value for s in stamps]
    return FundingAccrual(ns, [r / 3600.0 for r in rates_per_hour])


def test_hourly_rows_sum_over_the_bar():
    acc = _acc([f"2024-01-01 {h:02d}:00" for h in range(24)] + ["2024-01-02 00:00"], [1e-5 * (h + 1) for h in range(25)])
    assert acc.over("2024-01-01 00:00", "2024-01-01 01:00") == pytest.approx(1e-5)
    assert acc.over("2024-01-01 04:00", "2024-01-01 08:00") == pytest.approx(1e-5 * (5 + 6 + 7 + 8))
    assert acc.over("2024-01-01", "2024-01-02") == pytest.approx(1e-5 * sum(range(1, 25)))


def test_the_row_stamped_at_the_close_is_not_charged():
    # the bar [00:00, 01:00) closes at 01:00, when the 01:00 row is published: it belongs to the next bar
    acc = _acc(["2024-01-01 00:00", "2024-01-01 01:00"], [1e-5, 9.0])
    assert acc.over("2024-01-01 00:00", "2024-01-01 01:00") == pytest.approx(1e-5)


def test_eight_hour_rows_split_by_the_hours_held():
    # the declared stand-in: an 8-hour rate r stored as r / 8 per hour, one row each 8 hours
    acc = _acc(["2020-01-01 00:00", "2020-01-01 08:00", "2020-01-01 16:00", "2020-01-02 00:00"],
               [8e-5 / 8, 16e-5 / 8, 24e-5 / 8, 0.0])
    assert acc.over("2020-01-01", "2020-01-02") == pytest.approx(8e-5 + 16e-5 + 24e-5)
    assert acc.over("2020-01-01 08:00", "2020-01-01 12:00") == pytest.approx(8e-5)
    assert acc.over("2020-01-01 06:00", "2020-01-01 10:00") == pytest.approx(2e-5 + 4e-5)


def test_before_the_first_row_nothing_is_in_force():
    acc = _acc(["2024-01-01 12:00"], [1e-5])
    assert acc.over("2024-01-01 00:00", "2024-01-01 12:00") is None
    assert acc.over("2024-01-01 11:00", "2024-01-01 13:00") == pytest.approx(1e-5)


def test_the_venue_file_is_the_feeds_file():
    assert funding_venue("kraken") == "krakenfutures" and funding_venue("binance") == "binance"


@pytest.mark.skipif(not os.path.exists(os.path.join(DATA, "krakenfutures_BTCUSD_funding_1h.csv")),
                    reason="the Kraken funding file is not on disk")
def test_real_kraken_day_equals_its_24_rows():
    acc = build_funding_accrual(["BTCUSD"], DATA, "2026-06-01", "2026-06-30", "kraken")["BTCUSD"]
    df = pd.read_csv(os.path.join(DATA, "krakenfutures_BTCUSD_funding_1h.csv"), parse_dates=["timestamp"])
    day = df[(df.timestamp >= "2026-06-10") & (df.timestamp < "2026-06-11")]
    assert len(day) == 24
    assert acc.over("2026-06-10", "2026-06-11") == pytest.approx(day.funding_rate.sum(), rel=1e-9)


def test_outside_the_files_coverage_stops():
    from data.coverage import DataNotFetched
    with pytest.raises(DataNotFetched):
        build_funding_accrual(["BTCUSD"], DATA, "2017-01-01", "2017-02-01", "kraken")


def test_off_today_and_the_switch_is_cost_model_yaml(tmp_path):
    from backtest import venue_resolver as vr
    assert vr.funding_modelled("perp") is False
    r = vr.resolve("kraken", "perp")
    assert "model_funding" not in r and r["venue"]["funding_modelled"] is False
    y = tmp_path / "cost_model.yaml"
    y.write_text("perp:\n  funding:\n    modeled: true\n")
    assert vr.funding_modelled("perp", path=y) is True


@pytest.mark.skipif(not os.path.exists(os.path.join(DATA, "krakenfutures_BTCUSD_funding_1h.csv")),
                    reason="the Kraken funding file is not on disk")
def test_the_charge_names_its_sources():
    # across Kraken's first day: the stand-in's days, then the venue's own (written to the run's manifest)
    acc = build_funding_accrual(["BTCUSD"], DATA, "2025-12-01", "2025-12-20", "kraken")["BTCUSD"]
    assert [s["start"] for s in acc.sources] == ["2025-12-01", "2025-12-10"]
    assert "stand-in" in acc.sources[0]["source"].lower() and "stand-in" not in acc.sources[1]["source"].lower()
