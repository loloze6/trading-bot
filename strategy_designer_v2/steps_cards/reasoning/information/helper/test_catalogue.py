"""Tests of catalogue.py (card: ../card.md): a hand-made folder of tiny files gives the expected rows; the same disk
gives the same catalogue."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogue as C  # noqa: E402

OHLCV = ("timestamp,open,high,low,close,volume,close_time,quote_asset_volume,number_of_trades,"
         "taker_buy_base_asset_volume,taker_buy_quote_asset_volume,ignore\n")


def tiny(d):
    """A Kraken coin on two bars, a Binance coin's bars and funding, a global fear-greed index, a subfolder file with
    a column no table classes, and a file that is not data."""
    (d / "sub").mkdir(parents=True)
    (d / "kraken_AAAUSD_1d.csv").write_text(OHLCV + "2015-06-01,1,2,0.5,1.5,10,2015-06-01 23:59:59.999,15,3,,,0\n"
                                                    "2015-06-02,1.5,2,1,1.8,12,2015-06-02 23:59:59.999,20,4,,,0\n")
    (d / "kraken_AAAUSD_1h.csv").write_text(OHLCV + "2015-06-01 00:00:00,1,2,0.5,1.5,10,x,15,3,,,0\n")
    (d / "BBBUSDT_1h.csv").write_text(OHLCV + "2022-03-01 00:00:00,1,2,0.5,1.5,10,x,15,3,,,0\n")
    (d / "BBBUSDT_funding_8h.csv").write_text("timestamp,funding_rate,mark_price\n2022-03-01 00:00:00.000,0.0001,\n"
                                              "2022-03-02 08:00:00.000,,\n2022-03-03 16:00:00.000,-0.0002,\n")
    (d / "fear_greed_daily.csv").write_text("timestamp,fear_greed\n2018-02-01,30\n2018-02-02,40\n")
    (d / "sub" / "kraken_CCCUSD_1d.csv").write_text("timestamp,close,whale_count\n2019-01-01,3,7\n")
    (d / "README.md").write_text("not data\n")


def row(cat, kind, coin):
    return next(r for r in cat["rows"] if r["kind"] == kind and r["coin"] == coin)


def test_tiny_folder_gives_the_expected_rows(tmp_path):
    tiny(tmp_path)
    cat = C.build(tmp_path)
    assert cat["counts"]["files"] == 6 and cat["not_data"] == ["README.md"]
    assert cat["counts"]["coins"] == 3                                # AAA, BBB, CCC; the index is "all"
    a = row(cat, "price", "AAA")
    assert (a["available"], a["from"], a["to"], a["bar"], a["read_by_the_workflow"]) == \
        ("yes", "2015-06-01", "2015-06-02", ["1d", "1h"], "yes")
    assert row(cat, "volume", "AAA")["available"] == "yes"
    assert row(cat, "trades and the order book", "AAA")["available"] == "no"     # the taker-buy columns are empty
    req = row(cat, "on-chain", "AAA")["request"]
    assert req == {"from": "2016-01-01", "to": "2015-06-02", "covers_choose_part": False}   # ends before 2016
    b = row(cat, "price", "BBB")                                       # Binance bars: on disk, not the workflow's venue
    assert b["available"] == "yes" and b["read_by_the_workflow"].startswith("no: venue binance")
    f = row(cat, "derivatives", "BBB")
    assert (f["available"], f["from"], f["to"], f["bar"]) == ("yes", "2022-03-01", "2022-03-03", ["8h"])
    # Since 2026-12-17 (the data map) the Kraken venue drops no feed: a Binance funding file is not read for its venue
    # (the Kraken venue reads funding from krakenfutures_<SYMBOL>_funding_1h.csv), no longer for a dropped feed.
    assert f["read_by_the_workflow"].startswith("no: venue binance")
    assert f["request"] == {"from": "2022-03-01", "to": "2022-03-01", "covers_choose_part": False}
    g = row(cat, "sentiment and news", "all")
    assert (g["available"], g["from"], g["read_by_the_workflow"]) == ("yes", "2018-02-01", "yes")
    assert not any(r["coin"] == "all" and r["kind"] == "price" for r in cat["rows"])
    c = next(x for x in cat["files"] if x["file"] == "sub/kraken_CCCUSD_1d.csv")
    assert c["unclassed"] == ["whale_count"] and c["kinds"] == ["calendar", "price"]
    assert cat["other_assets"]["available"] == "no" and all(x["line"] for x in cat["other_assets"]["lines"])
    assert cat["counts"]["files_per_kind"]["derivatives"] == 1


def test_same_disk_same_catalogue(tmp_path):
    tiny(tmp_path / "data")
    for out in ("a", "b"):
        C.write(C.build(tmp_path / "data"), tmp_path / out)
    for name in ("catalogue.json", "catalogue.md"):
        assert (tmp_path / "a" / name).read_bytes() == (tmp_path / "b" / name).read_bytes()


def test_kinds_and_components_come_from_the_tables():
    classes = C.column_classes()
    assert classes["open"] == "price" and classes["funding_rate"] == "derivatives"
    assert classes["fear_greed"] == "sentiment and news"
    assert "FundingRateComponent" in C.components()["derivatives"]
