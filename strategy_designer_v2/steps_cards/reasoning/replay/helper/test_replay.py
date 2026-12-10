"""The replay frame's rules, on a fake part (no data)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay as rp  # noqa: E402


def spec(**kw):
    s = {"part": "step5", "portfolio": None, "setting": {"from": "2022-01-01", "months": 24}, "band_on": None,
         "setting_kind": "none", "chosen_on": ["2022-01-01", "2023-12-31"]}
    s.update(kw)
    return s


def test_the_band_follows_change_md():
    assert rp.settings_of(spec())[0] == [None]
    assert rp.settings_of(spec(band_on="months", setting_kind="length"))[0] == [16, 24, 36]


def test_the_judge_part_starts_after_chosen_on():
    assert rp.judge_from(spec()) == "2024-01-01"


def test_a_rule_chosen_on_the_last_days_is_not_judged():
    assert rp.run(spec(chosen_on=["2022-01-01", "2099-01-01"]))["verdict"] == "chosen on the judge part"


def test_an_unknown_or_unbuilt_part_stops():
    with pytest.raises(SystemExit):
        rp.part_module("ideas")


def test_no_change_is_not_judged(monkeypatch):
    class Fake:
        @staticmethod
        def replay(spec, settings):
            return {"inputs": "held only", "check": {"today_reproduced": True},
                    "by_setting": {str(s): {"decisions": [{"strategy": "a", "today": "in", "replayed": "in"}]} for s in settings}}
    monkeypatch.setattr(rp, "part_module", lambda name: Fake)
    r = rp.run(spec())
    assert r["verdict"] == "no change" and "judge" not in r


def test_the_same_portfolio_is_no_change():
    w0 = {"x/001-01.a1": 0.5, "x/018-05.b1": 0.5}
    short = lambda k: k.split("/")[-1]
    assert rp.same_portfolio({"decisions": []}, w0, short)
    assert rp.same_portfolio({"weights": {"001-01.a1": 0.5, "018-05.b1": 0.5}}, w0, short)
    assert not rp.same_portfolio({"weights": {"001-01.a1": 1.0}}, w0, short)
    assert not rp.same_portfolio({"coin_factors": {"BTC": 1.0}}, w0, short)


def test_judge_from_is_the_next_day_without_a_warning():
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert rp.judge_from(spec(chosen_on=["2016-01-01", "2021-12-31"])) == "2022-01-01"
