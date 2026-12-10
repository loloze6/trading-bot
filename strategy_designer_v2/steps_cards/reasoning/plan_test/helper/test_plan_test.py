"""Tests of plan_test's code checks (no model call): the vocabulary read from the definitions, near misses fixed,
the unreadable refused, the request's contents."""
import json, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_test as p  # noqa: E402

V, MODS = p.vocabulary(), p.modifiers()
CHOSEN = ["2016-01-01", "2021-12-31"]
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
    ({"kind": "replay", "replay": {"part": "ideas", "setting": {"from": "2022-01-01"}, "chosen_on": CHOSEN}, "expected": OUT}, "replay.part"),
    ({"kind": "replay", "replay": {"part": "step5", "setting": {}, "chosen_on": CHOSEN}, "expected": OUT}, "replay.setting"),
    ({"kind": "replay", "replay": {"part": "sizing", "setting": {"days": 365}, "setting_kind": "length", "band_on": "window",
                                   "chosen_on": CHOSEN}, "expected": OUT}, "band_on"),
    ({"kind": "replay", "replay": {"part": "step5", "setting": {"from": "2022-01-01"}, "chosen_on": ["2022-01-01", "2099-12-31"]},
      "expected": OUT}, "not before the last day"),
    ({"kind": "replay", "replay": {"part": "step5", "setting": {"from": "2022-01-01"}, "chosen_on": ["2023-12-31", "2022-01-01"]},
      "expected": OUT}, "start is after its end"),
    ({"kind": "replay", "replay": {"part": "step5", "setting": {"from": "2022-01-01"}, "chosen_on": "2022"}, "expected": OUT}, "chosen_on"),
    ({"kind": "replay", "replay": {"part": "admission", "setting": {"z": 2}, "setting_kind": "share", "band_on": "z",
                                   "chosen_on": CHOSEN}, "expected": OUT}, "cannot make the band"),
    ({"kind": "replay", "replay": {"part": "step5", "setting": {"from": "2022-01-01"}, "chosen_on": CHOSEN}}, "no expected"),
    ({"kind": "untestable", "request": {"kind": "funding"}}, "request.kind"),
    ({"kind": "a guess"}, "kind"),
])
def test_the_unreadable_is_refused(bad, why, monkeypatch, tmp_path):
    monkeypatch.setattr(p, "parts_dir", lambda: tmp_path)      # the frame's rules alone, whatever part is built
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


def test_a_replay_plan_is_a_spec_the_frame_can_run(monkeypatch, tmp_path):
    """A rule of the workflow is tested by a replay (common/replay.md): the spec's keys, checked by the frame's rules; the
    band's value read in its unit; an old `rule` answer read as a replay; a kind with no band has no band_on.
    The parts are taken as not built (an empty parts folder), so the names are free whatever is built."""
    monkeypatch.setattr(p, "parts_dir", lambda: tmp_path)
    plan, fixed = p.check({"kind": "Rules", "rule": " admission reads Sharpe ",
                           "replay": {"part": "Sizing", "setting": {"window_days": "365 days"}, "setting_kind": "length",
                                      "band_on": "window_days", "chosen_on": ["2016-01-01", "2021-12-31"]},
                           "expected": OUT}, V, MODS)
    assert plan["kind"] == "replay" and plan["rule"] == "admission reads Sharpe"
    assert plan["replay"] == {"part": "sizing", "portfolio": None, "setting": {"window_days": 365}, "band_on": "window_days",
                              "setting_kind": "length", "chosen_on": ["2016-01-01", "2021-12-31"]}
    assert any("'Rules' -> 'replay'" in f for f in fixed) and any("'Sizing'" in f for f in fixed)
    plan, fixed = p.check({"kind": "replay", "replay": {"part": "admission", "setting": {"bar": "return against holding"},
                                                        "band_on": "bar", "chosen_on": ["2016", "2021-12-31"]},
                           "expected": OUT}, V, MODS)
    assert plan["replay"]["setting_kind"] == "none" and plan["replay"]["band_on"] is None
    assert plan["replay"]["chosen_on"] == ["2016-01-01", "2021-12-31"]
    assert p.frame().settings_of(plan["replay"])[0] == [None]


def test_a_regime_split_may_name_one_element():
    """comparison.md: a regime split may name one element; the comparison tool decides which elements exist."""
    spec = {"subject": "trades", "measure": "mean", "split": ["strategy", "market_regime.agitation"], "baseline": "random_entry"}
    plan, _ = p.check({"kind": "comparison", "spec": spec, "expected": OUT}, V, MODS)
    assert plan["spec"]["split"] == ["strategy", "market_regime.agitation"]
    with pytest.raises(ValueError):
        p.check({"kind": "comparison", "spec": dict(spec, split=["market_regime.colour"]), "expected": OUT}, V, MODS)


def test_the_request_holds_the_replay_without_examples():
    r = p.replay_definition()
    for part in ("step5", "admission", "sizing", "regime"):
        assert f"**{part}**" in r
    assert "e.g." not in r and "(examples)" not in r and ".py" not in r and "`length`" in r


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


def test_a_built_parts_settings_are_pasted_and_checked(tmp_path, monkeypatch):
    """A built part declares SETTINGS (read without running it); the check refuses a name it does not declare and a
    setting_kind other than the declared one; a part not built keeps free names, said in `fixed`."""
    (tmp_path / "sizing.py").write_text('import nothing_that_exists\n'
                                        'SETTINGS = {"window_days": "the window the factors are measured on; days; its kind: length",\n'
                                        '            "method": "how they are measured; a word; its kind: none"}\n')
    monkeypatch.setattr(p, "parts_dir", lambda: tmp_path)
    assert p.part_settings("sizing")["window_days"]["kind"] == "length" and p.part_settings("step5") is None
    r = p.replay_definition()
    assert "`window_days`: the window the factors are measured on" in r and "**step5**: not built yet" in r
    base = {"part": "sizing", "setting": {"window_days": 365}, "setting_kind": "length", "band_on": "window_days",
            "chosen_on": CHOSEN}
    plan, fixed = p.check({"kind": "replay", "replay": base, "expected": OUT}, V, MODS)
    assert plan["replay"]["setting"] == {"window_days": 365} and not any("not checked" in f for f in fixed)
    with pytest.raises(ValueError, match="not a setting of the part sizing"):
        p.check({"kind": "replay", "replay": dict(base, setting={"window": 365}, band_on="window"), "expected": OUT}, V, MODS)
    with pytest.raises(ValueError, match="not the kind the part sizing declares"):
        p.check({"kind": "replay", "replay": dict(base, setting_kind="share", setting={"window_days": 0.5}), "expected": OUT}, V, MODS)
    with pytest.raises(ValueError, match="not the kind the part sizing declares"):
        p.check({"kind": "replay", "replay": dict(base, setting_kind="none", band_on=None), "expected": OUT}, V, MODS)
    plan, fixed = p.check({"kind": "replay", "replay": {"part": "step5", "setting": {"anything": "x"}, "chosen_on": CHOSEN},
                           "expected": OUT}, V, MODS)
    assert any("part step5 is not built yet" in f and "not checked" in f for f in fixed)
