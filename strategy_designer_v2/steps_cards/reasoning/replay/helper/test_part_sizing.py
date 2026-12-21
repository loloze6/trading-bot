"""The replay's part `sizing` (parts/sizing.py) and the Book at other factors (common/portfolio_book.py, `at_factors`)."""
import importlib.util, sys
from pathlib import Path

import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay as rp  # noqa: E402

sz_part = rp.part_module("sizing")


def spec(**kw):
    s = {"part": "sizing", "portfolio": None, "setting": {"from": "2022-01-01", "to": "2023-12-31", "days": 730},
         "band_on": "days", "setting_kind": "length", "chosen_on": ["2021-01-01", "2023-12-31"]}
    s.update(kw)
    return s


def test_the_window_of_a_setting_and_of_a_band_value():
    st = spec()["setting"]
    assert [str(d.date()) for d in sz_part.window(st, None)] == ["2022-01-01", "2023-12-31"]
    assert [str(d.date()) for d in sz_part.window(st, 487)] == ["2022-09-01", "2023-12-31"]
    assert [str(d.date()) for d in sz_part.window(st, 1095)] == ["2021-01-01", "2023-12-31"]
    assert rp.settings_of(spec())[0] == [487, 730, 1095]
    with pytest.raises(SystemExit):
        sz_part.window({"from": "2022-01-01", "to": "2023-12-31", "days": 700}, None)


def test_same_names_the_differences():
    a = {"coin_factor": {"X": 1.0, "Y": 2.0}, "default_coin_factor": 1.5, "correlation_factor": 1.2}
    assert sz_part.same(a, a) == {}
    b = {"coin_factor": {"X": 1.0, "Y": 2.1}, "default_coin_factor": 1.5, "correlation_factor": 1.3}
    assert sz_part.same(a, b) == {"Y": [2.0, 2.1], "correlation_factor": [1.2, 1.3]}


@pytest.fixture(scope="module")
def frames():
    """The live file's frames, on the records it was made on (common/live_file_records.py; option B, 2026-12-20)."""
    import live_file_records
    with live_file_records.pinned():
        return sz_part.inputs(spec())


def test_today_reproduced_and_the_filter_neutral(frames):
    """The step's functions on the whole history give the live file's factors; the window filter at the records'
    first and last day changes nothing."""
    f, R, P, w = frames
    today = sz_part.measured(R, P, w, f["coins"])
    cs = f["coin_scaling"]
    assert today["coin_factor"] == cs["coin_scalar"]
    assert today["correlation_factor"] == cs["correlation_factor"]
    assert today["default_coin_factor"] == cs["default_scalar"]
    assert today["worst_fall_at_the_factors"] == f["sizing_source"]["worst_fall_at_the_factors"]
    d = R.index.get_level_values("day")
    assert sz_part.same(today, sz_part.measured(R, P, w, f["coins"], d.min(), d.max())) == {}


def test_a_window_changes_the_factors(frames):
    f, R, P, w = frames
    a = sz_part.measured(R, P, w, f["coins"])
    b = sz_part.measured(R, P, w, f["coins"], *sz_part.window(spec()["setting"], None))
    assert sz_part.same(a, b)


@pytest.fixture(scope="module")
def book():
    sys.path.insert(0, str(rp.JUDGE))
    import judge as jg
    import live_file_records
    import portfolio_book as pb
    with live_file_records.pinned():
        return jg, pb, pb.Book(jg.ACCOUNT)


def test_the_book_at_today_s_factors_is_today_s_book(book):
    jg, pb, B = book
    cs = B.file["coin_scaling"]
    Bs = B.at_factors(cs["coin_scalar"], cs["correlation_factor"])
    assert (Bs.m == B.m).all()
    assert Bs.factors_fall() == B.factors_fall() == B.file["sizing_source"]["worst_fall_at_the_factors"]
    for split in (None, "2024-01-01"):
        a, b = (jg.evaluate(X, dict(B.weights), None, pb, split) for X in (Bs, B))
        # the judge's frame (change.md, 2026-12-10) measures each portfolio's factors again: both books give one result
        assert a == b


def test_the_coin_split_of_the_deepest_fall_is_exact(book):
    jg, pb, B = book
    r = sz_part.fall_by_coin(B, dict(B.weights), pb)
    assert r["split_gap"] < 1e-12
    assert abs(sum(r["position_share"].values()) - 1) < 1e-3
    assert abs(sum(r["loss_share"].values()) - 1) < 1e-3


def test_the_spec_is_refused_outside_settings_or_chosen_on():
    with pytest.raises(SystemExit, match="allowed names"):
        sz_part.check_spec(spec(setting={"from": "2022-01-01", "to": "2023-12-31", "months": 24}), [None])
    with pytest.raises(SystemExit, match="not inside chosen_on"):
        sz_part.check_spec(spec(chosen_on=["2022-01-01", "2023-12-31"]), [1095])
    with pytest.raises(SystemExit, match="not inside chosen_on"):
        sz_part.check_spec(spec(chosen_on=["2021-01-01", "2023-06-30"]), [None])
    sz_part.check_spec(spec(), [487, 730, 1095])
