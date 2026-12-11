"""Tests of the diagnosis helper (../card.md): the set runs through a stand-in compare.py on fixture results, facts.md
shows every row and count, the prompt carries no example column, and the answer's checks fix minor deviations and
refuse only an unreadable answer. No model call."""
import json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "common"))
import diagnose  # noqa: E402

FIX = HERE / "fixtures" / "compared"


def fake_compare(tmp_path):
    """A stand-in for reasoning/comparison/helper/compare.py: copies the fixture result named like the spec file, fails
    for any other."""
    p = tmp_path / "compare.py"
    p.write_text(
        "import sys, shutil, pathlib\n"
        f"fix = pathlib.Path({str(FIX)!r})\n"
        "spec, out = sys.argv[1], sys.argv[sys.argv.index('--out') + 1]\n"
        "name = pathlib.Path(spec).name.split('.')[0]\n"
        "src = fix / (name + '.json')\n"
        "if not src.exists(): sys.exit('no fixture for ' + name)\n"
        "shutil.copy(src, out)\n")
    return p


def test_set_shape():
    entries = json.loads(diagnosis_set().read_text())
    names = [e["name"] for e in entries]
    assert len(names) == len(set(names)) >= 7
    keys = {"subject", "portfolio", "measure", "split", "filter", "baseline", "parts", "test", "seed"}
    for e in entries:
        assert set(e["spec"]) == keys and e["question"]
        # R1: standard, no question tied to a date: every comparison reads all years, nothing chosen on one part
        assert "period" not in e["spec"]["split"] and e["spec"]["baseline"] != "other_part" and e["spec"]["parts"] == "all"
    splits = {s for e in entries for s in e["spec"]["split"]}
    assert {"year", "market", "market_regime", "coin_regime", "fall", "coin", "source_of_return"} <= splits
    assert any(e["spec"]["baseline"] == "random_entry" for e in entries)
    assert any(e["spec"]["test"] == "sign_across" for e in entries)


def diagnosis_set():
    return HERE / "diagnosis_set.json"


def test_run_set_and_facts_md(tmp_path):
    entries = json.loads(diagnosis_set().read_text())[:3]       # by_year, market_portfolio (no fixture), market_strategies
    comps = diagnose.run_set(entries, "P.json", compare=fake_compare(tmp_path))
    assert [("result" in c, "error" in c) for c in comps] == [(True, False), (False, True), (True, False)]
    assert all(c["spec"]["portfolio"] == "P.json" for c in comps)
    md = diagnose.facts_md(comps, "P.json")
    assert "## by_year" in md and "Failed: no fixture for market_portfolio" in md
    assert "| 2022 | 0.0314 | -1.169 | 1.201 | 365 | 15 |" in md           # every row, its counts shown
    assert "| down | sign_across | 16 | 1 | 0 | 0.0003 |" in md              # the sign test's counts
    assert md.count("| down | 001-01 |") == 1 and "| up | 001-01 | 2.82 |" in md


def test_missing_compare_stops(tmp_path):
    with pytest.raises(SystemExit):
        diagnose.run_set([], "P", compare=tmp_path / "none.py")


def test_prompt_has_no_example_column():
    text = (diagnose.COMMON / "hypothesis.md").read_text()
    clean = diagnose.without_examples(text)
    assert "Example" in text and "Example" not in clean
    assert "more falling windows since 2022" not in clean                 # an example of the aspect table
    assert len(diagnose.aspects(text)) == 10 and "data drawn" in diagnose.aspects(text)
    assert "| **market** | what the market itself did" in clean and "| how we label periods (regime) |" in clean
    pasted = diagnose.hypothesis_definition(text)
    assert pasted.startswith("## The aspects") and "## The fields" in pasted and "Example" not in pasted
    assert "entries lost their edge" not in pasted and "## What a hypothesis is" not in pasted


def test_parse():
    assert diagnose.parse("no json here") is None
    assert diagnose.parse('{"hypotheses": []}') is None
    assert diagnose.parse('```json\n{"hypotheses": [{"aspect": "market"}]}\n```') == [{"aspect": "market"}]
    assert diagnose.parse('Here: [{"aspect": "judge"}]') == [{"aspect": "judge"}]


def test_clean_fixes_minor_deviations():
    allowed = diagnose.aspects((diagnose.COMMON / "hypothesis.md").read_text())
    hs = [{"aspect": "Data_Drawn", "statement": " a  b ", "if_true": "x", "if_false": "y", "test_kind": "Comparison",
           "rests_on": "by_year: 2022 +3.1 %"},
          {"aspect": "luck", "statement": "s", "test_kind": "change"}]
    out, fixes = diagnose.clean(hs, allowed, 4)
    assert [h["id"] for h in out] == ["H004", "H005"]
    assert out[0]["aspect"] == "data drawn" and out[0]["test_kind"] == "comparison" and out[0]["statement"] == "a b"
    assert out[0]["rests_on"] == ["by_year: 2022 +3.1 %"]
    assert out[1]["aspect"] == "luck" and out[1]["if_true"] == "" and out[1]["rests_on"] == []
    assert all(h["source"] == "diagnosis" and h["parent"] is None for h in out)
    # Both out of the layer's frame (R4): "data drawn" is a rule of the workflow; "luck" is no aspect, test kind change.
    assert [h["status"] for h in out] == ["out of frame", "out of frame"]
    assert len(fixes) == 8


def test_clean_keeps_the_frame():
    """A hypothesis in the frame (aspect market, regime, information, ideas or portfolio; test kind comparison or
    pipeline) is open; one on a rule of the workflow, or planned as a change, is out of frame (R4)."""
    allowed = diagnose.aspects((diagnose.COMMON / "hypothesis.md").read_text())
    hs = [{"aspect": a, "statement": "s", "if_true": "t", "if_false": "f", "test_kind": k, "rests_on": ["x: 1"]}
          for a, k in (("regime", "comparison"), ("information", "pipeline"), ("sizing", "comparison"),
                       ("market", "change"), ("judge", "rule"))]
    out, _ = diagnose.clean(hs, allowed, 1)
    assert [h["status"] for h in out] == ["open", "open", "out of frame", "out of frame", "out of frame"]


def test_main_with_given_facts(tmp_path, monkeypatch):
    monkeypatch.setattr(diagnose, "STEP", tmp_path)
    monkeypatch.setattr(diagnose, "ROOT", tmp_path)
    facts = tmp_path / "facts_in.md"
    facts.write_text("# facts\n## by_year\n| 2022 | +3.1 % |\n")
    answers = iter(["sorry, no json", json.dumps({"hypotheses": [
        {"aspect": a, "statement": "s", "if_true": "t", "if_false": "f", "test_kind": "comparison",
         "rests_on": ["by_year: 2022 +3.1 %"]} for a in ("market", "regime", "judge", "information", "execution",
                                                          "portfolio", "ideas", "test")]})])
    seen = []

    def call(model, system, request):
        seen.append(request)
        return next(answers), 0.25

    monkeypatch.setattr(diagnose, "CATALOGUE", tmp_path / "none.md")
    monkeypatch.setattr(diagnose, "CATALOGUE_FIXTURE", tmp_path / "cat.md")
    (tmp_path / "cat.md").write_text("catalogue\n")
    out = diagnose.main(["--campaign", "t", "--facts", str(facts)], call=call)
    run = tmp_path / "t_run"
    assert len(out) == 8 and len(list((run / "hypotheses").glob("H*.json"))) == 8
    rec = json.loads((run / "call.json").read_text())
    assert rec["calls"] == 2 and rec["cost"] == 0.5 and rec["aspects_count"] == 5 and rec["within_8_to_15"]
    assert rec["in_frame"] == 5 and len(rec["out_of_frame"]) == 3
    assert "could not be read" in seen[1] and "| 2022 | +3.1 % |" in seen[0] and "Example" not in seen[0]
    assert (run / "facts.md").read_text().startswith("# facts")


def test_main_refuses_unreadable_twice(tmp_path, monkeypatch):
    monkeypatch.setattr(diagnose, "STEP", tmp_path)
    monkeypatch.setattr(diagnose, "ROOT", tmp_path)
    monkeypatch.setattr(diagnose, "CATALOGUE", tmp_path / "none.md")
    monkeypatch.setattr(diagnose, "CATALOGUE_FIXTURE", tmp_path / "cat.md")
    (tmp_path / "cat.md").write_text("c\n")
    (tmp_path / "f.md").write_text("f\n")
    with pytest.raises(SystemExit):
        diagnose.main(["--campaign", "u", "--facts", str(tmp_path / "f.md")], call=lambda m, s, r: ("nothing", 0.1))
    rec = json.loads((tmp_path / "u_run" / "call.json").read_text())
    assert rec["calls"] == 2 and "refused" in rec and (tmp_path / "u_run" / "answer.txt").exists()
