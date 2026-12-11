"""Tests of run_brief's own logic (no model call, no backtest): the brief's ideas, the budget, the checks."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_brief as rb  # noqa: E402

HELPER = Path(__file__).resolve().parent / "run_brief.py"


def test_a_brief_s_ideas_are_those_with_its_number(tmp_path):
    for n in ("012-01_a", "012-02_b", "002-01_c", "012-01_a.b1_d"):
        (tmp_path / f"{n}.md").write_text("x")
    assert [p.stem for p in rb.ideas_of(Path("012_some-theory.md"), tmp_path)] == ["012-01_a", "012-02_b"]   # not a line's idea


def test_the_budget_is_the_run_s_total(tmp_path):
    assert rb.spent(tmp_path) == 0.0
    (tmp_path / "journal.jsonl").write_text(json.dumps({"usd": 0.25}) + "\n" + json.dumps({"usd": 0.5}) + "\n")
    assert rb.spent(tmp_path) == 0.75


def run(*args):
    return subprocess.run([sys.executable, str(HELPER), *args], capture_output=True, text=True)


def test_refused_before_any_call(tmp_path):
    brief = tmp_path / "012_x.md"
    brief.write_text("---\n---\nA theory.\n")
    assert "ends in _run" in run(str(brief), "--run", "x", "--python", "p").stderr
    assert "exactly one" in run("--run", "x_run", "--python", "p").stderr
    assert "exactly one" in run(str(brief), "--theme", "t", "--run", "x_run", "--python", "p").stderr
    assert "no brief file" in run(str(tmp_path / "nope.md"), "--run", "x_run", "--python", "p").stderr
    assert "positive" in run(str(brief), "--run", "x_run", "--python", "p", "--budget", "0").stderr


def test_step_1_answers_read_by_write_brief():
    # topic 50: a source whose only theory is already a brief gets no new brief; the existing one is named
    out = "already indexed: 033_swing-scaled-fall-next-day-rebound\ncost: 0.06 USD, attempts: 1\n"
    assert rb.ALREADY_INDEXED.search(out).group(1) == "033_swing-scaled-fall-next-day-rebound"
    assert not rb.BRIEF_LINE.search(out) and not rb.NOT_RESEARCHABLE.search(out)


def test_a_run_in_the_new_data_use_gets_its_file_once(tmp_path, monkeypatch):
    monkeypatch.setattr(rb.coins, "data_use_file", lambda run: tmp_path / "loop" / run / "data_use.json")
    monkeypatch.setattr(rb.coins, "data_use", lambda run: json.loads((tmp_path / "loop" / run / "data_use.json").read_text())
                        if (tmp_path / "loop" / run / "data_use.json").exists() else None)
    monkeypatch.setattr(rb, "ORCH", tmp_path)
    assert rb.start_data_use("a_run", None) is None                  # without the flag: nothing written, the old data use
    assert not (tmp_path / "loop" / "a_run").exists()
    drawn = []
    monkeypatch.setattr(rb.coins, "new_data_use", lambda run, python: drawn.append((run, python)) or
                        {"version": 2, "research_coins": ["BTC"], "windows": "w.json"})
    du = rb.start_data_use("a_run", 2, "venv_py")
    assert json.loads((tmp_path / "loop" / "a_run" / "data_use.json").read_text()) == du and drawn == [("a_run", "venv_py")]
    assert rb.start_data_use("a_run", 2, "venv_py") == du and rb.start_data_use("a_run", None) == du   # resumed: kept as written
    assert drawn == [("a_run", "venv_py")]                           # a run already started keeps its coins: no new draw
    (tmp_path / "run_idea" / "b_run").mkdir(parents=True)
    (tmp_path / "run_idea" / "b_run" / "table.json").write_text("[]")
    import pytest
    with pytest.raises(SystemExit):                                  # ideas tested in the old data use: refused
        rb.start_data_use("b_run", 2, "venv_py")


def test_a_target_box_not_one_of_twelve_is_refused_before_any_call(tmp_path):
    """Next steps B2.1 (common/target_box.md): the option takes 'auto' or one of the twelve boxes."""
    brief = tmp_path / "012_x.md"
    brief.write_text("---\n---\nA theory.\n")
    out = run(str(brief), "--run", "nosuchbox_test_run", "--python", "p", "--target-box", "rising, long")
    assert out.returncode != 0 and "twelve boxes" in out.stderr
    assert not rb.target_box.box_file("nosuchbox_test_run").exists()


def test_a_boxed_run_refuses_a_brief_that_does_not_name_its_box(tmp_path):
    """The operator, 2026-11-27 (common/target_box.md): a boxed run's brief names a regime and a side holding the box;
    otherwise refused, with the reason, before step 2."""
    import shutil
    brief = tmp_path / "012_x.md"
    brief.write_text("---\nregime: rising\nside: short only\n---\nA theory.\n")
    run_name = "boxcheck_test_run"
    try:
        out = run(str(brief), "--run", run_name, "--python", "p", "--target-box", "falling calm, long")
        assert out.returncode != 0 and "not a brief for the run's box (falling calm, long)" in out.stderr
        assert "does not hold falling calm" in out.stderr and "not long" in out.stderr
        assert not (rb.STEPS / "02_ideation" / run_name).exists()
    finally:
        shutil.rmtree(rb.ORCH / "loop" / run_name, ignore_errors=True)


def test_step_1_is_told_the_run_only_in_a_boxed_run_or_in_the_new_data_use(monkeypatch, tmp_path):
    """Step 1 gets `--run` when the run has a direction (B2.1: the box in its theme; topic 59: or kinds of idea only) or
    a data_use.json (A12: its research coins as the brief's instruments); otherwise its call as before."""
    seen = []

    class J:
        def __init__(self, *a):
            pass

        def step(self, name, cmd, *a, **k):
            seen.append([str(c) for c in cmd])
            return "not researchable: x\n", None
    monkeypatch.setattr(rb, "Journal", J)
    monkeypatch.setattr(rb.target_box, "run_direction", lambda run: {"regime": "falling calm", "side": "long"} if run == "box_run"
                        else {"kinds": {"horizon": ["weeks"]}} if run == "kinds_run" else None)
    monkeypatch.setattr(rb.coins, "data_use", lambda run: {"version": 2, "research_coins": ["BTC"]} if run == "du_run" else None)
    rb.write_brief("plain_run", theme="t")
    rb.write_brief("box_run", theme="t")
    rb.write_brief("du_run", theme="t")
    rb.write_brief("kinds_run", theme="t")
    assert "--run" not in seen[0] and seen[1][-2:] == ["--run", "box_run"] and seen[2][-2:] == ["--run", "du_run"]
    assert seen[3][-2:] == ["--run", "kinds_run"]


def test_a_brief_s_ideas_name_it_in_their_header(tmp_path):
    """B13 (E3): an idea taken from another run, from another brief with the same number, is not this brief's."""
    (tmp_path / "060-01_own.md").write_text("---\nbrief: 060_mine\n---\nIdea: a.\n")
    (tmp_path / "060-01_taken.md").write_text("---\nbrief: 060_theirs\ntaken-from: x_run\n---\nIdea: b.\n")
    assert [p.stem for p in rb.ideas_of(Path("060_mine.md"), tmp_path)] == ["060-01_own"]


def test_the_same_theme_resumes_with_its_brief(tmp_path, monkeypatch):
    """Called again with the same theme on a run that has its brief, step 1 is not called again: the run resumes with
    the brief recorded in its journal (the card: a step whose output exists is not called again). Another theme on the
    same run gets its own brief. The real journal; step 1's helper replaced by a stub that writes a numbered brief."""
    import run_idea
    briefs = tmp_path / "briefs"
    briefs.mkdir()
    calls = []

    def step1(cmd):
        calls.append(cmd)
        b = briefs / f"{130 + len(calls)}_theory.md"
        b.write_text("---\n---\nA theory.\n")
        return f"brief: {b}\ncost: 0.40 USD\n", 0.4, 0

    monkeypatch.setattr(run_idea, "call", step1)
    monkeypatch.setattr(run_idea, "STEPS", tmp_path)            # the journal's paths, relative to the tmp folder
    monkeypatch.setattr(rb, "ORCH", tmp_path / "orch")
    monkeypatch.setattr(rb, "BRIEFS", briefs)
    theme = "When the market falls hard and fast, prices recover part of it within days."
    first, why = rb.write_brief("t_run", theme=theme)
    assert why is None and first.name == "131_theory.md" and len(calls) == 1
    again, why = rb.write_brief("t_run", theme="  " + theme.replace(" ", "  ") + "\n")   # the same theme, spaced otherwise
    assert again == first and len(calls) == 1                                           # resumed: no step 1 call
    other, _ = rb.write_brief("t_run", theme="Another theory.")
    assert other.name == "132_theory.md" and len(calls) == 2
    assert rb.write_brief("u_run", theme=theme)[0].name == "133_theory.md"                # another run: its own brief
    lines = [json.loads(l) for l in (tmp_path / "orch/run_brief/t_run/journal.jsonl").read_text().splitlines()]
    assert [(l["step"], l["action"].split(":")[0]) for l in lines] == [
        ("step1_brief", "called"), ("step1_input", "recorded"), ("step1_brief", "skipped"),
        ("step1_brief", "called"), ("step1_input", "recorded")]
    assert rb.spent(tmp_path / "orch/run_brief/t_run") == 0.8                          # the resume costs nothing
    first.unlink()                                                                     # its brief gone: step 1 again
    assert rb.write_brief("t_run", theme=theme)[0].name == "134_theory.md"
