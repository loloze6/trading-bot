"""Tests of plan_test's code checks (no model call): the vocabulary read from the definitions, near misses fixed,
the unreadable refused, the request's contents."""
import json, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_test as p  # noqa: E402

V = p.vocabulary()

OUT = [{"id": "E1", "rule": "at least 12 of 17 lower, p < 0.05", "verdict": "supported"},
       {"id": "E2", "rule": "p >= 0.05", "verdict": "rejected"}]


def test_the_vocabulary_is_the_definitions():
    # a change to comparison.md or change.md shows here: the plans' lists follow the definitions
    assert V["subject"] == ["portfolio", "strategies", "trades"]
    assert V["baseline"] == ["none", "holding", "random_entry", "other_part"]
    assert V["test"] == ["none", "sign_across", "difference"]
    assert {"market", "period", "market_regime", "source_of_return", "fall", "coin_age"} <= set(V["split"])
    assert not {"old", "new"} & set(V["split"])
    assert {"best_gain", "kept", "calmar"} <= set(V["measure"])
    assert V["filter"] == {"coins": ["all", "old"], "sides": ["all", "long", "short"], "period": ["all", "before", "from"]}
    assert {"correlation"} <= set(V["measure"]) and "bars_held" in V["split"]
    assert len(V["boxes"]) == 12 and "falling calm, short" in V["boxes"]
    assert "derivatives" in V["information"] and len(V["information"]) == 8


def test_near_misses_are_fixed_and_listed():
    a = {"kind": "Comparison", "spec": {"subject": "Strategy", "measure": "Sharpe", "split": "Markets",
                                        "filter": {"coins": "OLD"}, "baseline": "other-part", "period_split": "2022",
                                        "test": "sign across"},
         "expected": [dict(OUT[0], verdict="Supported"), OUT[1]], "why": "w"}
    plan, fixed = p.check(a, V)
    s = plan["spec"]
    assert (plan["kind"], s["subject"], s["measure"], s["split"], s["baseline"], s["test"]) == \
        ("comparison", "strategies", "sharpe", ["market"], "other_part", "sign_across")
    assert s["filter"] == {"coins": "old", "sides": "all", "period": "all"} and s["period_split"] == "2022-01-01"
    assert plan["expected"][0]["verdict"] == "supported" and len(fixed) == 10
    assert s["parts"] == "all" and s["seed"] == 0 and s["portfolio"] is None


def test_the_period_split_takes_the_default_when_a_period_is_read():
    plan, fixed = p.check({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean",
                                                          "split": ["market", "period"]}, "expected": OUT}, V)
    assert plan["spec"]["period_split"] == "2022-01-01" and any("default" in f for f in fixed)


@pytest.mark.parametrize("bad, why", [
    ({"kind": "comparison", "spec": {"subject": "coins", "measure": "mean"}, "expected": OUT}, "spec.subject"),
    ({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean", "split": ["a", "b", "c"]}, "expected": OUT}, "at most two"),
    ({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean"}}, "no expected"),
    ({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean"}, "expected": [{"rule": "x", "verdict": "maybe"}]}, "verdict"),
    ({"kind": "pipeline", "direction": {}, "expected": OUT}, "theme"),
    ({"kind": "pipeline", "direction": {"theme": "T.", "target_box": "sideways, long"}, "expected": OUT}, "target_box"),
    ({"kind": "change", "change": {"kind": "remove", "strategies": ["a"]}, "expected": OUT}, "plans a comparison or a pipeline"),
    ({"kind": "replay", "replay": {"part": "step5"}, "expected": OUT}, "plans a comparison or a pipeline"),
    ({"kind": "rule", "expected": OUT}, "plans a comparison or a pipeline"),
    ({"kind": "untestable", "request": {"kind": "funding"}}, "request.kind"),
    ({"kind": "a guess"}, "kind"),
])
def test_the_unreadable_is_refused(bad, why):
    with pytest.raises(ValueError, match=why):
        p.check(bad, V)


def test_pipeline_and_untestable():
    """A pipeline plan is a research direction (common/direction.md): a theme, a box of the twelve or none, a kind of
    information; a box written in other words is read as the box."""
    plan, fixed = p.check({"kind": "pipeline", "direction": {"theme": " T.  U. ", "target_box": "Falling Calm , short",
                                                             "information": "Price"}, "expected": OUT}, V)
    assert plan["direction"] == {"theme": "T. U.", "target_box": "falling calm, short", "information": "price"}
    assert any("target_box" in f for f in fixed)
    plan, _ = p.check({"kind": "pipeline", "brief": {"theory": "T."}, "expected": OUT}, V)
    assert plan["direction"] == {"theme": "T.", "target_box": None, "information": None}
    plan, _ = p.check({"kind": "untestable", "request": {"kind": "Derivatives", "coins": "all", "from": "2016-01-01"}}, V)
    assert plan["request"]["kind"] == "derivatives" and plan["expected"] == []


def test_the_answer_is_read_in_a_block_or_bare():
    assert p.parse('Here:\n```json\n{"kind": "change"}\n```')["kind"] == "change"
    assert p.parse('{"kind": "comparison", "why": "a {b}"} trailing')["kind"] == "comparison"
    with pytest.raises(ValueError):
        p.parse("no plan")


def test_the_request_holds_the_hypothesis_boxes_and_catalogue_and_the_system_its_definitions():
    h = json.loads((p.HERE / "fixtures" / "hypotheses" / "H005.json").read_text())
    r = p.request_of(h, "CATALOGUE TEXT", V)
    assert h["if_false"] in r and "falling calm, short" in r and "CATALOGUE TEXT" in r and "H005" not in r
    assert "own_results" not in r and "replay" not in r.lower()
    s = p.with_common((p.HERE / "system_prompt.md").read_text())
    assert "{{" not in s and "sign_across" in s and "P5" in s and "stronger portfolio" in s
    assert "The judge" not in s and "modifier" not in s


def test_a_supported_hypothesis_direction_is_asked_as_a_pipeline():
    r = p.request_of({"statement": "s", "parent": "H001", "test_kind": "pipeline", "gap_points": 127.2,
                      "gap_evidence": "comparison/c_run/H001.json: choppy agitated, flat"}, "cat", V)
    assert "write the pipeline plan" in r and "127.2" in r


def test_a_regime_split_may_name_one_element():
    """comparison.md: a regime split may name one element; the comparison tool decides which elements exist."""
    spec = {"subject": "trades", "measure": "mean", "split": ["strategy", "market_regime.agitation"], "baseline": "random_entry"}
    plan, _ = p.check({"kind": "comparison", "spec": spec, "expected": OUT}, V)
    assert plan["spec"]["split"] == ["strategy", "market_regime.agitation"]
    with pytest.raises(ValueError):
        p.check({"kind": "comparison", "spec": dict(spec, split=["market_regime.colour"]), "expected": OUT}, V)


def test_a_retest_reads_its_hypothesis_and_the_earlier_tests(tmp_path):
    """A test id H001.2: the hypothesis is H001's; the request carries test H001's plan and reading."""
    import json as _json
    run = "c_run"
    (tmp_path / "diagnosis" / run / "hypotheses").mkdir(parents=True)
    (tmp_path / "diagnosis" / run / "hypotheses" / "H001.json").write_text(_json.dumps({"id": "H001", "statement": "s"}))
    (tmp_path / "plan_test" / run).mkdir(parents=True)
    (tmp_path / "plan_test" / run / "H001.json").write_text(_json.dumps({"kind": "comparison", "spec": {"subject": "portfolio"},
                                                                         "expected": [{"id": "E1", "rule": "r", "verdict": "supported"}]}))
    (tmp_path / "read_test" / run).mkdir(parents=True)
    (tmp_path / "read_test" / run / "H001.json").write_text(_json.dumps({"verdict": "open", "reading": "no before-2022 cell"}))
    assert p.hypothesis_file("c", "H001.2", tmp_path / "diagnosis" / run / "hypotheses").name == "H001.json"
    e = p.earlier_tests("c", "H001.2", tmp_path)
    assert len(e) == 1 and e[0]["test"] == "H001" and e[0]["verdict"] == "open" and "before-2022" in e[0]["reading"]
    assert p.earlier_tests("c", "H001", tmp_path) == []
    req = p.request_of({"statement": "s"}, "cat", V, e)
    assert "[THE EARLIER TESTS OF THIS HYPOTHESIS]" in req and "never the same test again" in req


def test_a_spec_the_comparison_tool_refuses_is_refused():
    """The tool's own check: a trades subject has no holding baseline (reasoning/comparison/helper/compare.py)."""
    assert p.tool_check({"subject": "trades", "measure": "best_gain", "baseline": "holding"}) is not None
    assert p.tool_check({"subject": "trades", "measure": "best_gain", "baseline": "random_entry"}) is None


