"""Tests of step 2, hypotheses (../card.md): the prompt carries the decided definition without examples; code checks
the answer (one position, a full address, no two sharing (box, position), nothing out of the step, information read
against the catalogue); a step back is given the rejected hypotheses with their numbers. No model call."""
import json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "common"))
import hypothesize as hz  # noqa: E402

AVAILABLE = ["calendar", "price", "volume"]


def answer(**kw):
    h = {"statement": "A long strategy in falling agitated markets that earns while the portfolio rises.",
         "position": "rise without cost", "box": "falling agitated, long", "behaviour": "Sharp falls rebound.",
         "information": "price + volume", "if_true": "rarer in the falls", "if_false": "not rarer",
         "rests_on": ["falls_by_box: -3.0"], "parent": None}
    h.update(kw)
    return h


def test_the_prompt_carries_the_decided_definition_without_examples():
    text = hz.definition_text((HERE.parents[2] / "common" / "hypothesis.md").read_text())
    for s in ("rise without cost", "hedge", "both ways", "rise with cost", "There is room when", "`behaviour`"):
        assert s in text
    assert "Read by the code until the rebuild" not in text and "The aspects" not in text   # the old frame stays out
    assert "122-02" not in text and "018-05" not in text and "2026-12" not in text            # findings of past campaigns
    assert "Limit" not in text                                                               # not a decided rule


def test_a_sentence_naming_a_date_or_a_strategy_is_dropped():
    out = hz.without_findings("Four positions. Seen on v8 (2026-12-13): 122-02.d1 earns.\n\n| a | b |\n|---|---|\n| x 001-01 | y |\n| z | w |\n")
    assert "Four positions." in out and "Seen on" not in out and "001-01" not in out and "| z | w |" in out


def test_a_full_hypothesis_is_written_with_the_fields_and_status_open():
    kept, aside, fixes = hz.clean([answer()], 1, [], AVAILABLE, "diagnosis")
    assert not aside and len(kept) == 1
    h = kept[0]
    assert list(h) == list(hz.FIELDS)
    assert h["id"] == "H001" and h["status"] == "open" and h["source"] == "diagnosis"
    assert h["box"] == "falling agitated, long" and h["position"] == "rise without cost"


def test_minor_deviations_are_fixed_and_recorded():
    kept, aside, fixes = hz.clean([answer(position="Rise_Without-Cost", box="Falling, Agitated; LONG")], 7, [], AVAILABLE, "diagnosis")
    assert kept[0]["id"] == "H007" and kept[0]["position"] == "rise without cost" and kept[0]["box"] == "falling agitated, long"
    assert len(fixes) == 2


def test_no_position_or_no_full_address_is_set_aside():
    kept, aside, _ = hz.clean([answer(position="hedge-ish"), answer(box="falling, long"), answer(behaviour=""),
                               answer(box="rising calm, both")], 1, [], AVAILABLE, "diagnosis")
    assert not kept and len(aside) == 4 and all(a["why"].startswith("incomplete") for a in aside)


def test_no_two_share_box_and_position_in_the_answer_or_the_campaign():
    earlier = [{"box": "rising calm, short", "position": "hedge"}]
    kept, aside, _ = hz.clean([answer(), answer(statement="Another."), answer(box="rising calm, short", position="hedge"),
                               answer(position="hedge")], 2, earlier, AVAILABLE, "diagnosis")
    assert [h["id"] for h in kept] == ["H002", "H003"]          # the numbers follow the kept ones
    assert [a["answer"] for a in aside] == [2, 3] and all("same box and position" in a["why"] for a in aside)


@pytest.mark.parametrize("stmt", [
    "Remove the held strategy 018-05 so the falls shrink.",
    "Re-weight the strategies the portfolio holds in rising markets.",
    "Protect the existing longs with a stop in falling markets.",
    "Change the admission rule so a hedge can enter.",
])
def test_a_remedy_on_held_strategies_or_a_rule_is_out_of_the_step(stmt):
    kept, aside, _ = hz.clean([answer(statement=stmt)], 1, [], AVAILABLE, "diagnosis")
    assert not kept and aside[0]["why"].startswith("out of the step")


def test_a_new_strategy_statement_is_not_out_of_the_step():
    assert hz.out_of_step("A new short strategy that earns when the held longs lose in falling calm markets.") is None


def test_a_kind_no_data_provides_gives_needs_information():
    kept, _, _ = hz.clean([answer(information="funding rates and price"), answer(box="rising calm, long", information="on-chain flows"),
                           answer(box="rising calm, short", information="the order of tweets")], 1, [], AVAILABLE, "diagnosis")
    assert [h["status"] for h in kept] == ["needs information"] * 3
    assert kept[0]["information_request"] == ["derivatives"] and kept[1]["information_request"] == ["on-chain"]
    assert kept[2]["information_request"][0].startswith("no kind")


def test_available_kinds_are_the_catalogue_s_read_by_the_workflow():
    cat = {"rows": [{"kind": "price", "available": "yes", "read_by_the_workflow": "yes"},
                    {"kind": "derivatives", "available": "yes", "read_by_the_workflow": "no: dropped"},
                    {"kind": "on-chain", "available": "no", "read_by_the_workflow": "no"}]}
    assert hz.available_kinds(cat) == ["price"]


def test_a_step_back_is_given_the_rejected_with_their_numbers_and_names_a_parent():
    rejected = [{"hypothesis": "H002", "position": "hedge", "box": "rising calm, short", "rule": "points below zero",
                 "numbers": {"points_falls": 0.4, "share_falls": 0.1, "points_by_fall": {"fall 1": 0.4}}, "statement": "S."}]
    req = hz.request_text("FACTS", "DEF", "CAT", [{"id": "H002", "position": "hedge", "box": "rising calm, short",
                                                   "status": "open", "statement": "S."}], rejected)
    assert "no room" in req and '"points_falls": 0.4' in req and "another position or another address" in req
    kept, _, fixes = hz.clean([answer(parent="H002"), answer(box="choppy calm, long", parent="H999")], 3, [], AVAILABLE,
                              "reading", {"H002"})
    assert kept[0]["parent"] == "H002" and kept[1]["parent"] is None and kept[0]["source"] == "reading"
    assert any("H999" in f for f in fixes)


def test_main_writes_the_files_with_a_stub_call(tmp_path, monkeypatch):
    camp = "unit_test_hz"
    diag = tmp_path / "diagnosis" / f"{camp}_run"
    diag.mkdir(parents=True)
    (diag / "facts.md").write_text("# facts\n")
    monkeypatch.setattr(hz, "DIAGNOSIS", tmp_path / "diagnosis")
    monkeypatch.setattr(hz, "STEP", tmp_path / "hypotheses")
    monkeypatch.setattr(hz, "ROOM", tmp_path / "room")
    monkeypatch.setattr(hz, "available_kinds", lambda: AVAILABLE)
    calls = []

    def stub(model, system, request):
        calls.append(request)
        return json.dumps({"hypotheses": [answer(), answer(position="hedge", box="falling calm, short")]}), 0.25
    kept, rec = hz.main(["--campaign", camp], call=stub)
    run = tmp_path / "hypotheses" / f"{camp}_run"
    assert sorted(p.name for p in run.glob("H*.json")) == ["H001.json", "H002.json"]
    assert rec["cost"] == 0.25 and rec["turn"] == 1 and rec["by_position"]["hedge"] == 1
    # a step back: H002 rejected by step 3
    (tmp_path / "room" / f"{camp}_run").mkdir(parents=True)
    (tmp_path / "room" / f"{camp}_run" / "H002.json").write_text(json.dumps(
        {"hypothesis": "H002", "verdict": "rejected", "position": "hedge", "box": "falling calm, short",
         "rule": "r", "numbers": {"points_falls": 1.0}}))
    kept2, rec2 = hz.main(["--campaign", camp, "--step-back"], call=lambda m, s, r: (json.dumps(
        {"hypotheses": [answer(box="choppy calm, short", position="hedge", parent="H002")]}), 0.1))
    assert [h["id"] for h in kept2] == ["H003"] and kept2[0]["parent"] == "H002" and rec2["rejected_given"] == ["H002"]
    with pytest.raises(SystemExit):                       # every rejected one answered
        hz.main(["--campaign", camp, "--step-back"], call=stub)
