"""E3's rule on hand-made boxes, and its measure against the box reader on one real record (when on this machine)."""
import json, sys
from pathlib import Path

import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import e3  # noqa: E402  (adds the step's helpers to the path)

A, B, C = ("choppy calm", "long"), ("falling calm", "long"), ("falling calm", "short")


def test_equal_gains_give_rule_5_today():
    import judge as jg
    boxes = {"x": [A, B], "y": [A], "z": [B, C], "u": [B]}
    gains = {k: {b: 0.001 for b in bs} for k, bs in boxes.items()}
    sh, equal = e3.shares(boxes, gains)
    cells = pd.DataFrame([{"key": k, "regime": b[0], "box_side": b[1], "in_boxes": True} for k, bs in boxes.items() for b in bs])
    assert equal == []
    assert e3.weights(boxes, sh) == pytest.approx(jg.rule5(cells, list(boxes)))


def test_shares_in_proportion_and_zero_below_zero():
    boxes = {"x": [A], "y": [A], "z": [A]}
    sh, _ = e3.shares(boxes, {"x": {A: 0.003}, "y": {A: 0.001}, "z": {A: -0.002}})
    assert sh[A] == pytest.approx({"x": 0.75, "y": 0.25, "z": 0.0})


def test_a_box_where_none_earns_is_shared_equally():
    boxes = {"x": [A], "y": [A]}
    sh, equal = e3.shares(boxes, {"x": {A: -0.001}, "y": {A: None}})
    assert equal == [A] and sh[A] == pytest.approx({"x": 0.5, "y": 0.5})


def test_most_crowded_box_and_its_tie_and_the_variant():
    boxes = {"x": [A, B], "y": [A, B], "z": [C], "u": [C]}
    gains = {"x": {A: 0.003, B: 0.001}, "y": {A: 0.001, B: 0.003}, "z": {C: 0.001}, "u": {C: 0.001}}
    sh, _ = e3.shares(boxes, gains)
    w = e3.weights(boxes, sh)                     # A and B tie (2 each): the smallest share among them
    assert w["x"] == pytest.approx(0.25) and w["y"] == pytest.approx(0.25)
    boxes2 = {"x": [A, B], "y": [A], "z": [A]}     # x's most crowded box is A (3), its share in B is 1
    sh2, _ = e3.shares(boxes2, {"x": {A: 0.002, B: 0.001}, "y": {A: 0.001}, "z": {A: 0.001}})
    assert e3.weights(boxes2, sh2)["x"] == pytest.approx(0.5)
    assert e3.weights(boxes2, sh2, "min_all")["x"] == pytest.approx(0.5)
    boxes3 = {"x": [A, B], "y": [A, B], "z": [A]}  # x earns nothing in B, where y earns
    sh3, _ = e3.shares(boxes3, {"x": {A: 0.002, B: 0.0}, "y": {A: 0.001, B: 0.001}, "z": {A: 0.001}})
    assert e3.weights(boxes3, sh3)["x"] == pytest.approx(0.5)      # its 0 in a less crowded box does not count
    assert e3.weights(boxes3, sh3, "min_all")["x"] == 0.0           # the variant: a cliff


def test_box_sums():
    assert e3.box_sums({"x": [A, B], "y": [A]}, {"x": 0.6, "y": 0.5}) == {A: 1.1, B: 0.6}


def test_gain_equals_the_box_reader_on_a_real_record():
    import boxes as bx
    import update as up
    import combine as cb
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    k = "night9_fallcalmfade_run__074-01.b1.d2_run-break-fade-steep-slide_1d"
    if k not in rows or not up.has_common_record(rows[k]):
        pytest.skip("the record is not on this machine")
    rec = up.record_dir(rows[k])
    theirs = bx.read_book(rec)["cells"]
    mine = e3.box_gains(rec)["boxes"]
    for b, v in theirs.items():
        assert (mine[b]["gain"] is None and v["return"] is None) or mine[b]["gain"] == pytest.approx(v["return"], abs=1e-15)
        assert mine[b]["days"] == v["days"]
    cut = e3.box_gains(rec, "2021-12-31")["boxes"]
    held, _ = e3.box_days(rec)
    assert held.next_day.max() > pd.Timestamp("2021-12-31")                 # the record goes past the cut
    assert sum(v["days"] for v in cut.values()) == int((held.next_day <= pd.Timestamp("2021-12-31")).sum())
