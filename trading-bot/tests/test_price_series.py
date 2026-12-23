"""The joined price series (data/price_series.py, tools/join_kraken_prices.py): what each bar holds, and which file a run reads."""
import csv
import datetime as dt

import pytest

from data import coverage, price_series
from data.data_manager import DataManager
from data.other_coins import first_day
from tools import fetch_kraken_futures_candles as fetch
from tools import join_kraken_prices as j
from tools.derive_kraken_bars import aggregate

DAY = "2024-01-0{}"


def spot_hours(days, price=100.0, skip=()):
    """Spot's hourly rows: price 100, 2 coins and 3 trades an hour; no row for the hours in `skip` (no trade)."""
    out = []
    for d in days:
        for h in range(24):
            t = f"{DAY.format(d)} {h:02d}:00:00"
            if t not in skip:
                out.append([t, str(price), str(price + 1), str(price - 1), str(price), "2.0", t[:14] + "59:59.999", "200.0", "3", "", "", "0"])
    return out


def futures_hours(days, first_hour=0, price=200.0, skip=()):
    out = [[f"{DAY.format(d)} {h:02d}:00:00", str(price + h), str(price + h + 1), str(price - 5), str(price + h + 0.5), "7"]
           for d in days for h in range(24)]
    return [r for r in out[first_hour:] if r[0] not in skip]


def write(path, header, rows):
    with path.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(header); w.writerows(rows)


@pytest.fixture
def data(tmp_path):
    """Spot 1 to 5 January without its 02:00 hour of the 4th; Futures from the 2nd at 11:00 to the 4th, 05:00 of the 4th missing."""
    hours = spot_hours(range(1, 6), skip=(f"{DAY.format(4)} 02:00:00",))
    for bar, n in j.HOURS.items():
        write(tmp_path / f"kraken_XUSD_{bar}.csv", j.HEADER, hours if n == 1 else aggregate(hours, n))
        coverage.record(tmp_path, f"kraken_XUSD_{bar}.csv", None, DAY.format(5), "test")
    write(tmp_path / "krakenfutures_XUSD_price_1h.csv", fetch.HEADER,
          futures_hours(range(2, 5), first_hour=11, skip=(f"{DAY.format(4)} 05:00:00",)))
    coverage.record(tmp_path, "krakenfutures_XUSD_price_1h.csv", None, DAY.format(4), "test")
    return tmp_path


def rows(path):
    return list(csv.reader(path.open()))[1:]


def test_before_the_join_spot_unchanged_after_it_futures_price_with_spot_volume(data):
    done, _ = j.build("XUSD", data)
    for bar in j.HOURS:
        spot = rows(data / f"kraken_XUSD_{bar}.csv")
        got = rows(data / "joined" / f"kraken_XUSD_{bar}.csv")
        before = [r for r in spot if r[0][:10] < DAY.format(3)]              # the 2nd is not a full day on Futures
        assert got[:len(before)] == before
        assert got[-1][0][:10] == DAY.format(4)                              # Futures end first: no price past them
        assert done[f"kraken_XUSD_{bar}.csv"][:2] == (None, dt.date(2024, 1, 4))
    day = {r[0]: r for r in rows(data / "joined" / "kraken_XUSD_1d.csv")}[DAY.format(3)]
    assert [float(x) for x in day[1:6]] == [200.0, 224.0, 195.0, 223.5, 48.0] and day[8] == "72"
    block = {r[0]: r for r in rows(data / "joined" / "kraken_XUSD_4h.csv")}[f"{DAY.format(3)} 04:00:00"]
    assert [float(x) for x in block[1:6]] == [204.0, 208.0, 195.0, 207.5, 8.0]
    assert float(block[7]) == 8.0 * 207.5


def test_an_hour_without_a_spot_trade_has_no_volume_and_one_without_a_candle_has_no_row(data):
    j.build("XUSD", data)
    got = {r[0]: r for r in rows(data / "joined" / "kraken_XUSD_1h.csv")}
    quiet = got[f"{DAY.format(4)} 02:00:00"]
    assert float(quiet[4]) == 202.5 and float(quiet[5]) == 0 and quiet[8] == "0"
    assert f"{DAY.format(4)} 05:00:00" not in got


def test_a_coin_without_a_perpetual_keeps_spot_and_one_not_fetched_is_refused(data):
    (data / "krakenfutures_XUSD_price_1h.csv").unlink()
    j.build("XUSD", data)
    assert (data / "joined" / "kraken_XUSD_1h.csv").read_bytes() == (data / "kraken_XUSD_1h.csv").read_bytes()
    (data / "krakenfutures_XUSD_analytics_1d.csv").write_text("")
    with pytest.raises(ValueError, match="not fetched"):
        j.build("XUSD", data)


def test_the_setting_chooses_the_folder_and_a_wrong_name_is_refused(data, monkeypatch):
    monkeypatch.delenv(price_series.SETTING, raising=False)
    assert price_series.name() == "spot" and price_series.folder(data) == data and price_series.folder("a") == "a"
    monkeypatch.setenv(price_series.SETTING, "joined")
    assert price_series.folder(data) == data / "joined"
    monkeypatch.setenv(price_series.SETTING, "futures")
    with pytest.raises(ValueError):
        price_series.name()


def test_the_traded_coin_and_the_other_coins_read_the_same_series(monkeypatch):
    """Both readers ask for their file in the series' folder."""
    import data.data_manager as dm
    seen = []

    class Asked(Exception):
        pass

    def spy(*a, data_dir, **k):
        seen.append(str(data_dir)); raise Asked

    monkeypatch.setattr(dm, "HistoricalDataFetcher", spy)
    for series in ("spot", "joined"):
        monkeypatch.setenv(price_series.SETTING, series)
        with pytest.raises(Asked):
            DataManager(["BTCUSD"], interval_seconds=86400, mode="backtest").fetch_historical_data("BTCUSD", "2024-01-01", "2024-01-02", exchange="kraken")
    assert seen[1] == seen[0] + "/joined"


def test_the_first_day_is_read_in_the_series_folder(data, monkeypatch):
    j.build("XUSD", data)
    monkeypatch.setenv(price_series.SETTING, "joined")
    (data / "kraken_XUSD_1d.csv").unlink()
    assert str(first_day("XUSD", "kraken", data).date()) == DAY.format(1)


def test_the_candle_tool_pages_adds_and_refuses_a_changed_day(tmp_path, monkeypatch):
    base = int(dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc).timestamp())
    price = {"p": "1.0"}

    def answer(url, tries=6):
        t, end = (int(x.split("=")[1]) for x in url.split("?")[1].split("&"))
        hours = [s for s in range(base, base + 5 * 86400, 3600) if t <= s <= end]
        return {"candles": [{"time": s * 1000, "open": price["p"], "high": "2", "low": "1", "close": "1", "volume": 0} for s in hours[:30]],
                "more_candles": len(hours) > 30}

    monkeypatch.setattr(fetch, "get", answer)
    _, done = fetch.fetch("XUSD", dt.date(2024, 1, 2), tmp_path)
    path = tmp_path / "krakenfutures_XUSD_price_1h.csv"
    assert len(rows(path)) == 48 and done == (path.name, None, dt.date(2024, 1, 2))
    fetch.fetch("XUSD", dt.date(2024, 1, 4), tmp_path)
    assert len(rows(path)) == 96 and len({r[0] for r in rows(path)}) == 96
    price["p"] = "1"                                                     # the same price written another way: added, the old rows as they were
    was = path.read_bytes(); fetch.fetch("XUSD", dt.date(2024, 1, 5), tmp_path)
    assert len(rows(path)) == 120 and path.read_bytes().startswith(was)
    before, price["p"] = path.read_bytes(), "1.5"
    said, done = fetch.fetch("XUSD", dt.date(2024, 1, 6), tmp_path)
    assert "NOT written" in said and done is None and path.read_bytes() == before


def test_the_join_is_after_the_last_hole_of_more_than_a_day():
    hours = [[r[0]] for r in futures_hours(range(1, 9), first_hour=5)]
    assert j.join_day(hours) == dt.date(2024, 1, 2)
    assert j.join_day([r for r in hours if not DAY.format(3) <= r[0][:10] <= DAY.format(5)]) == dt.date(2024, 1, 6)
    assert j.join_day([]) is None


def test_a_daily_file_that_writes_midnight_keeps_its_volume_and_its_way_of_writing(data):
    """19 of the 66 daily files write '2024-01-03 00:00:00', the others '2024-01-03'."""
    path = data / "kraken_XUSD_1d.csv"
    write(path, j.HEADER, [[r[0] + " 00:00:00"] + r[1:] for r in rows(path)])
    j.build("XUSD", data)
    got = {r[0]: r for r in rows(data / "joined" / path.name)}
    assert all(len(t) == 19 for t in got) and got[f"{DAY.format(3)} 00:00:00"][5] == "48.0"
