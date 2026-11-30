"""Tests of the idea's category record (common/idea_category.py; common/idea_category_record.md)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import idea_category as IC  # noqa: E402

TREND = {"class": "VolatilityScaledReturnComponent", "params": {}, "weight": 1.0}
FLIPPED = {"class": "VolatilityScaledReturnComponent", "params": {}, "weight": 1.0, "transforms": [{"op": "negate"}]}


def config(*comps, detector=(), hold=None):
    c = {"strategies": {"regimes": {"r1": {"components": list(comps)}}}, "regime_detector": {"components": list(detector)}}
    if hold:
        c["strategies"]["min_holding_bars"] = hold
    return c


def test_the_sign_makes_trend_or_reversal_and_the_hold_makes_the_horizon():
    c = IC.category(config(TREND, hold=10), "1d")
    assert c["source_of_return"] == "trend" and c["horizon"] == "weeks" and c["hold_hours"] == 240
    assert c["information"] == "price" and c["method"] == "one rule" and c["signal_form"] == ""
    assert IC.category(config(FLIPPED), "4h")["source_of_return"] == "reversal"
    assert IC.category(config(FLIPPED), "4h")["horizon"] == "within a day"


def test_two_reading_components_are_several_rules_and_the_regime_s_own_detector_is_left_out():
    both = IC.category(config(TREND, FLIPPED), "1d")
    assert both["source_of_return"] == "trend + reversal" and both["method"] == "several rules combined"
    regime = {"id": "regime_trend", "class": "MovingAverageAgeComponent", "params": {}}
    assert IC.category(config(TREND, detector=[regime]), "1d") == IC.category(config(TREND), "1d")


def test_a_class_without_a_classing_row_is_visible_not_refused():
    c = IC.category(config(TREND, {"class": "NoSuchNewComponent", "params": {}}), "1d")
    assert c["source_of_return"] == IC.UNCLASSED and c["unclassed"] == ["NoSuchNewComponent"]


def test_the_record_is_written_beside_the_config_and_read_back(tmp_path):
    cfg = tmp_path / "001-01_x_1d_config.json"
    cfg.write_text(json.dumps(config(TREND)))
    rec = IC.write_category(cfg)
    f = tmp_path / "001-01_x_1d_category.json"
    assert f.exists() and json.loads(f.read_text()) == rec == IC.read_category(cfg)
    other = tmp_path / "002-01_y_4h_config.json"                 # tested before: computed, nothing written
    other.write_text(json.dumps(config(FLIPPED)))
    assert IC.read_category(other)["source_of_return"] == "reversal"
    assert not (tmp_path / "002-01_y_4h_category.json").exists()
    assert IC.read_category(tmp_path / "none_1d_config.json") is None
