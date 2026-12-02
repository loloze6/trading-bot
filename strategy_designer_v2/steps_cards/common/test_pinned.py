"""Tests of common/pinned.py (common/pinned_environment.md): a helper started on another interpreter than the pinned
environment is started again under --python, or refuses; every helper makes the check first."""
import ast
import os
import subprocess
import sys
from importlib import metadata
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
STEPS = HERE.parent
sys.path.insert(0, str(HERE))
import pinned  # noqa: E402


def other_environment(tmp_path):
    """A requirements file this interpreter does not match: pandas pinned at a version nobody has."""
    f = tmp_path / "requirements.txt"
    f.write_text("# a comment\npandas==0.0.0\npytest==" + metadata.version("pytest") + "\n")
    return f


def test_the_pins_are_read_from_trading_bots_requirements():
    p = pinned.pins()
    assert p["pandas"] == "2.3.3" and p["numpy"] and "pytest" in p
    assert all("#" not in v for v in p.values())


def test_on_the_pinned_environment_the_check_returns(tmp_path):
    f = tmp_path / "requirements.txt"
    f.write_text("pytest==" + metadata.version("pytest") + "\n")
    assert pinned.ensure(["helper.py"], f) is None


def test_on_another_interpreter_without_python_it_refuses_and_names_what_differs(tmp_path):
    with pytest.raises(SystemExit) as e:
        pinned.ensure(["check_profitability.py", "RECORD"], other_environment(tmp_path))
    assert "pandas" in str(e.value) and "pinned 0.0.0" in str(e.value) and "not run" in str(e.value)
    assert "pytest" not in str(e.value)


def test_on_another_interpreter_with_python_it_starts_the_same_command_under_it(tmp_path, monkeypatch):
    class Started(Exception):
        pass

    def execv(path, args):          # os.execv never returns: the process becomes the new command
        raise Started(path, args)
    monkeypatch.setattr(os, "execv", execv)
    argv = ["run_idea.py", "x.md", "--run", "a_run", "--python", "/venv/bin/python"]
    with pytest.raises(Started) as e:
        pinned.ensure(argv, other_environment(tmp_path))
    assert e.value.args == ("/venv/bin/python", ["/venv/bin/python"] + argv)
    with pytest.raises(Started) as e:
        pinned.ensure(["loop.py", "--python=/venv/bin/python"], other_environment(tmp_path))
    assert e.value.args[0] == "/venv/bin/python"


def test_when_python_names_this_same_interpreter_it_refuses_instead_of_starting_again(tmp_path, monkeypatch):
    monkeypatch.setattr(os, "execv", lambda *a: pytest.fail("started again"))
    with pytest.raises(SystemExit) as e:
        pinned.ensure(["run_idea.py", "--python", sys.executable], other_environment(tmp_path))
    assert "not the pinned environment either" in str(e.value)


def helpers():
    """Every helper a person or another helper starts: a script of the cards with a __main__ block (topics' and runs'
    one-off scripts and the tests apart)."""
    out = []
    for f in sorted(STEPS.rglob("*.py")):
        rel = f.relative_to(STEPS).parts
        if rel[0] in ("topics", "runs") or f.name.startswith("test_") or f.name == "pinned.py":
            continue
        if 'if __name__ == "__main__":' in f.read_text():
            out.append(f)
    return out


def test_every_helper_makes_the_check_first_in_its_main_block():
    found = helpers()
    assert len(found) >= 30
    missing = []
    for f in found:
        tree = ast.parse(f.read_text())
        block = next(n for n in tree.body if isinstance(n, ast.If) and "__main__" in ast.unparse(n.test))
        calls = [ast.unparse(s) for s in block.body]
        first_call = next(c for c in calls if not c.startswith(("sys.path.insert", "import ")))
        if first_call != "pinned.ensure()":
            missing.append(str(f.relative_to(STEPS)))
    assert missing == []


def run_helper(helper, args, requirements):
    """Start a real helper as a script, on this interpreter, with the pinned environment read from `requirements`."""
    code = (f"import runpy, sys; sys.path.insert(0, {str(HERE)!r}); import pinned; pinned.REQUIREMENTS = {str(requirements)!r};"
            f" sys.argv = {[str(helper)] + [str(a) for a in args]!r}; runpy.run_path({str(helper)!r}, run_name='__main__')")
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)


def test_a_step_started_on_another_interpreter_refuses_and_writes_nothing(tmp_path):
    out = tmp_path / "checks"
    r = run_helper(STEPS / "06_profitability/helper/check_profitability.py", [tmp_path / "no_record", "--checks-dir", out],
                   other_environment(tmp_path))
    assert r.returncode == 1 and "pinned environment" in r.stderr and "pandas" in r.stderr
    assert not out.exists()


def test_an_orchestrator_started_on_another_interpreter_runs_again_under_python(tmp_path):
    fake = tmp_path / "venv_python"
    fake.write_text('#!/bin/sh\necho "started under venv_python with: $*"\n')
    fake.chmod(0o755)
    run_idea = STEPS / "orchestration/run_idea/helper/run_idea.py"
    r = run_helper(run_idea, ["idea.md", "--run", "a_run", "--python", fake], other_environment(tmp_path))
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == f"started under venv_python with: {run_idea} idea.md --run a_run --python {fake}"
