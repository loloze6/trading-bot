"""Tests of step 2, hypotheses (../card.md; the order of A1, 2026-12-14): the prompt carries the decided definition
without examples and the pairs with room; code sets box and position from the pair given, one hypothesis per pair,
nothing out of the step, information read against the catalogue. No model call."""
import json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "common"))
import hypothesize as hz  # noqa: E402

AVAILABLE = ["calendar", "price", "volume"]


def answer(**kw):
    h = {"place": 1, "statement": "A long strategy in falling agitated markets that earns while the portfolio rises.",
         "behaviour": "Sharp falls rebound.", "information": "price + volume", "if_true": "with it, higher",
         "if_false": "with it, lower", "rests_on": ["falls_by_box: -3.0"]}
    h.update(kw)
    return h


def place(box, position, room=True):
    return {"box": box, "position": position, "room": room, "rule": "r", "points_by_fall": {"fall 1": -1.0},
            "points_rest": 2.0, "share_by_fall": {"fall 1": 0.1}, "share_rest": 0.2}


PLACES = [place("falling agitated, long", "rise without cost"), place("falling calm, short", "hedge"),
          place("rising calm, long", "rise with cost")]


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


def test_box_and_position_are_set_by_code_from_the_place():
    kept, aside, fixes = hz.clean([answer(), answer(place=2, box="rising calm, long", position="both ways")], PLACES, 1, AVAILABLE)
    assert not aside and [h["id"] for h in kept] == ["H001", "H002"]
    assert list(kept[0]) == list(hz.FIELDS) and kept[0]["status"] == "open" and kept[0]["source"] == "diagnosis"
    assert (kept[0]["box"], kept[0]["position"]) == ("falling agitated, long", "rise without cost")
    assert (kept[1]["box"], kept[1]["position"]) == ("falling calm, short", "hedge")     # the model's box ignored


def test_a_place_named_by_box_and_position_is_read_and_recorded():
    kept, aside, fixes = hz.clean([answer(place="x", box="Rising calm; LONG", position="Rise_with-Cost")], PLACES, 4, AVAILABLE)
    assert kept[0]["id"] == "H004" and kept[0]["box"] == "rising calm, long" and len(fixes) == 1


def test_not_a_place_a_place_twice_or_incomplete_is_set_aside():
    kept, aside, _ = hz.clean([answer(), answer(statement="Again."), answer(place=9), answer(place=None, box="choppy calm, long",
                               position="hedge"), answer(place=3, behaviour="")], PLACES, 1, AVAILABLE)
    assert [h["id"] for h in kept] == ["H001"]
    assert [a["why"].split(":")[0] for a in aside] == ["pair already written", "not a pair given", "not a pair given", "incomplete"]


@pytest.mark.parametrize("stmt", [
    "Remove the held strategy 018-05 so the falls shrink.",
    "Re-weight the strategies the portfolio holds in rising markets.",
    "Protect the existing longs with a stop in falling markets.",
    "Change the admission rule so a hedge can enter.",
])
def test_a_remedy_on_held_strategies_or_a_rule_is_out_of_the_step(stmt):
    kept, aside, _ = hz.clean([answer(statement=stmt)], PLACES, 1, AVAILABLE)
    assert not kept and aside[0]["why"].startswith("out of the step")


def test_a_new_strategy_statement_is_not_out_of_the_step():
    assert hz.out_of_step("A new short strategy that earns when the held longs lose in falling calm markets.") is None


def test_a_kind_no_data_provides_gives_needs_information():
    kept, _, _ = hz.clean([answer(information="funding rates and price"), answer(place=2, information="on-chain flows"),
                           answer(place=3, information="the order of tweets")], PLACES, 1, AVAILABLE)
    assert [h["status"] for h in kept] == ["needs information"] * 3
    assert kept[0]["information_request"] == ["derivatives"] and kept[1]["information_request"] == ["on-chain"]
    assert kept[2]["information_request"][0].startswith("no kind")


def test_available_kinds_are_the_catalogue_s_read_by_the_workflow():
    cat = {"rows": [{"kind": "price", "available": "yes", "read_by_the_workflow": "yes"},
                    {"kind": "derivatives", "available": "yes", "read_by_the_workflow": "no: dropped"},
                    {"kind": "on-chain", "available": "no", "read_by_the_workflow": "no"}]}
    assert hz.available_kinds(cat) == ["price"]


def test_the_request_gives_each_place_with_its_numbers():
    req = hz.request_text("FACTS", "DEF", "CAT", PLACES)
    assert '1. box "falling agitated, long", position "rise without cost"' in req and "fall 1: -1.00" in req
    assert "one hypothesis for each" in req


def test_main_writes_the_files_with_a_stub_call(tmp_path, monkeypatch):
    camp = "unit_test_hz"
    diag = tmp_path / "diagnosis" / f"{camp}_run"
    diag.mkdir(parents=True)
    (diag / "facts.md").write_text("# facts\n")
    rd = tmp_path / "room" / f"{camp}_run"
    rd.mkdir(parents=True)
    (rd / "pairs.json").write_text(json.dumps({"pairs": PLACES + [place("choppy calm, long", "hedge", room=False)]}))
    monkeypatch.setattr(hz, "DIAGNOSIS", tmp_path / "diagnosis")
    monkeypatch.setattr(hz, "STEP", tmp_path / "hypotheses")
    monkeypatch.setattr(hz, "ROOM", tmp_path / "room")
    monkeypatch.setattr(hz, "available_kinds", lambda: AVAILABLE)
    seen = []

    def stub(model, system, request):
        seen.append(request)
        return json.dumps({"hypotheses": [answer(), answer(place=2)]}), 0.25
    kept, rec = hz.main(["--campaign", camp], call=stub)
    run = tmp_path / "hypotheses" / f"{camp}_run"
    assert sorted(p.name for p in run.glob("H*.json")) == ["H001.json", "H002.json"]
    assert rec["cost"] == 0.25 and rec["places_left"] == 1 and "choppy calm" not in seen[0]   # no room: not given
    kept2, rec2 = hz.main(["--campaign", camp], call=lambda m, s, r: (json.dumps({"hypotheses": [answer()]}), 0.1))
    assert [h["id"] for h in kept2] == ["H003"] and kept2[0]["box"] == "rising calm, long"   # only the pair left
    with pytest.raises(SystemExit):
        hz.main(["--campaign", camp], call=stub)
