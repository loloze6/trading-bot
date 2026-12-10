"""Tests of plan_test's code checks (no model call): the vocabulary read from the definitions, near misses fixed,
the unreadable refused, the request's contents."""
import json, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_test as p  # noqa: E402

V, MODS = p.vocabulary(), p.modifiers()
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
    assert V["change_kind"] == ["add", "modify", "remove"]
    assert "derivatives" in V["information"] and len(V["information"]) == 8
    assert [m["name"] for m in MODS] == ["keep_gain", "own_results", "fast_vol", "stretch"]


def test_near_misses_are_fixed_and_listed():
    a = {"kind": "Comparison", "spec": {"subject": "Strategy", "measure": "Sharpe", "split": "Markets",
                                        "filter": {"coins": "OLD"}, "baseline": "other-part", "period_split": "2022",
                                        "test": "sign across"},
         "expected": [dict(OUT[0], verdict="Supported"), OUT[1]], "why": "w"}
    plan, fixed = p.check(a, V, MODS)
    s = plan["spec"]
    assert (plan["kind"], s["subject"], s["measure"], s["split"], s["baseline"], s["test"]) == \
        ("comparison", "strategies", "sharpe", ["market"], "other_part", "sign_across")
    assert s["filter"] == {"coins": "old", "sides": "all", "period": "all"} and s["period_split"] == "2022-01-01"
    assert plan["expected"][0]["verdict"] == "supported" and len(fixed) == 10
    assert s["parts"] == "all" and s["seed"] == 0 and s["portfolio"] is None


def test_the_period_split_takes_the_default_when_a_period_is_read():
    plan, fixed = p.check({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean",
                                                          "split": ["market", "period"]}, "expected": OUT}, V, MODS)
    assert plan["spec"]["period_split"] == "2022-01-01" and any("default" in f for f in fixed)


@pytest.mark.parametrize("bad, why", [
    ({"kind": "comparison", "spec": {"subject": "coins", "measure": "mean"}, "expected": OUT}, "spec.subject"),
    ({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean", "split": ["a", "b", "c"]}, "expected": OUT}, "at most two"),
    ({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean"}}, "no expected"),
    ({"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean"}, "expected": [{"rule": "x", "verdict": "maybe"}]}, "verdict"),
    ({"kind": "change", "change": {"kind": "modify", "modifier": {"name": "trailing_stop", "setting": 1}}, "expected": OUT}, "modifier.name"),
    ({"kind": "change", "change": {"kind": "modify"}, "expected": OUT}, "names its modifier"),
    ({"kind": "change", "change": {"kind": "remove", "strategies": "all"}, "expected": OUT}, "remove"),
    ({"kind": "pipeline", "brief": {}, "expected": OUT}, "theory"),
    ({"kind": "rule", "rule": {"what": "step 6's bar"}, "expected": OUT}, "replay"),
    ({"kind": "rule", "rule": {"what": "w", "replay": "r"}}, "no expected"),
    ({"kind": "untestable", "request": {"kind": "funding"}}, "request.kind"),
    ({"kind": "a guess"}, "kind"),
])
def test_the_unreadable_is_refused(bad, why):
    with pytest.raises(ValueError, match=why):
        p.check(bad, V, MODS)


def test_a_change_names_its_modifier_and_setting_in_its_unit():
    for setting, want in ((0.5, 0.5), ("1/2", 0.5), ("60 days", 60), ("2", 2)):
        plan, _ = p.check({"kind": "change", "change": {"kind": "Modify", "modifier": {"name": "keep-gain", "setting": setting}},
                           "expected": OUT}, V, MODS)
        assert plan["change"]["modifier"] == {"name": "keep_gain", "setting": want}
        assert plan["change"]["strategies"] == "all" and plan["change"]["candidate"] is None


def test_pipeline_and_untestable():
    plan, fixed = p.check({"kind": "pipeline", "brief": {"theory": "T.", "side": "long only", "threshold": 3}, "expected": OUT}, V, MODS)
    assert plan["brief"] == {"theory": "T.", "side": "long only"} and "threshold" in fixed[0]
    plan, _ = p.check({"kind": "untestable", "request": {"kind": "Derivatives", "coins": "all", "from": "2016-01-01"}}, V, MODS)
    assert plan["request"]["kind"] == "derivatives" and plan["expected"] == []


def test_the_answer_is_read_in_a_block_or_bare():
    assert p.parse('Here:\n```json\n{"kind": "change"}\n```')["kind"] == "change"
    assert p.parse('{"kind": "comparison", "why": "a {b}"} trailing')["kind"] == "comparison"
    with pytest.raises(ValueError):
        p.parse("no plan")


def test_the_request_holds_the_hypothesis_modifiers_and_catalogue_and_the_system_its_definitions():
    h = json.loads((p.HERE / "fixtures" / "hypotheses" / "H005.json").read_text())
    r = p.request_of(h, MODS, "CATALOGUE TEXT")
    assert h["if_false"] in r and "`own_results`" in r and "CATALOGUE TEXT" in r and "H005" not in r
    s = p.with_common((p.HERE / "system_prompt.md").read_text())
    assert "{{" not in s and "sign_across" in s and "P5" in s and "The judge" in s


def test_a_rule_plan_names_the_rule_and_its_replay():
    plan, _ = p.check({"kind": "Rules", "rule": {"what": " step 6 reads the portfolio ", "replay": "the verdicts of runs X"},
                       "expected": OUT}, V, MODS)
    assert plan["kind"] == "rule" and plan["rule"] == {"what": "step 6 reads the portfolio", "replay": "the verdicts of runs X"}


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
    req = p.request_of({"statement": "s"}, [], "cat", e)
    assert "[THE EARLIER TESTS OF THIS HYPOTHESIS]" in req and "never the same test again" in req


def test_a_spec_the_comparison_tool_refuses_is_refused():
    """The tool's own check: a trades subject has no holding baseline (reasoning/comparison/helper/compare.py)."""
    assert p.tool_check({"subject": "trades", "measure": "best_gain", "baseline": "holding"}) is not None
    assert p.tool_check({"subject": "trades", "measure": "best_gain", "baseline": "random_entry"}) is None
