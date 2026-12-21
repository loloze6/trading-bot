"""Tests of the components step's code: the wishes and their answers, the unblocking rule, the answer's parsing, the
files a build writes, a build undone (failed or cut short). No model call, no backtest (a fake call stands in for the model)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_component as B  # noqa: E402
import wishes as W  # noqa: E402

WISHLIST = """# Component wish list

## 003-01_a_1d
- Component: VolumeRatio: volume over its mean | measures: situation

## 012-01_b_1d
- Component: VolumeRatio: the same | measures: situation
- Component: LowerWick: the wick | measures: situation
"""


def run_with_wishes(root, run="x_run"):
    d = root / "03_test_plan" / run / "plans"
    d.mkdir(parents=True)
    (d / "COMPONENT_WISHLIST.md").write_text(WISHLIST)
    return d


def index(root, *lines):
    (root / "components").mkdir(exist_ok=True)
    (root / "components" / "INDEX.md").write_text("# header\n\n" + "".join(l + "\n" for l in lines))


def test_open_and_answered_wishes(tmp_path):
    run_with_wishes(tmp_path)
    assert [w[1:3] for w in W.open_wishes(["x_run"], tmp_path)] == [
        ("003-01_a_1d", "VolumeRatio"), ("012-01_b_1d", "VolumeRatio"), ("012-01_b_1d", "LowerWick")]
    index(tmp_path, "x_run | 003-01_a_1d | VolumeRatio | built: VolumeRatioComponent {}")
    assert len(W.open_wishes(["x_run"], tmp_path)) == 2
    assert W.answered(["x_run"], tmp_path)[0][3].startswith("built:")
    assert W.open_wishes(["other_run"], tmp_path) == []


def test_unblocked_needs_every_wish_answered_and_a_changed_catalogue(tmp_path):
    plans = run_with_wishes(tmp_path)
    cat = tmp_path / "catalogue.md"
    cat.write_text("v1")
    old = W.catalogue_version(cat)
    (plans / "003-01_a_1d.md").write_text(f"---\noutcome: missing-components\ncatalogue: {old}\n---\n")
    (plans / "012-01_b_1d.md").write_text("---\noutcome: missing-components\n---\n")          # before the field existed
    index(tmp_path, "x_run | 003-01_a_1d | VolumeRatio | exists: VolumeRatioComponent {}",
          "x_run | 012-01_b_1d | VolumeRatio | built: VolumeRatioComponent {}",
          "x_run | 012-01_b_1d | LowerWick | cannot build: no idea")
    assert not W.unblocked(plans / "003-01_a_1d.md", tmp_path, cat)         # same catalogue: the same refusal again
    cat.write_text("v2")
    assert W.unblocked(plans / "003-01_a_1d.md", tmp_path, cat)
    assert not W.unblocked(plans / "012-01_b_1d.md", tmp_path, cat)         # one wish cannot be built: still blocked
    (plans / "p_1d.md").write_text("---\noutcome: plan\n---\n")
    assert not W.unblocked(plans / "p_1d.md", tmp_path, cat)


CAT = """There are 2 classes.
## Component rows
### Regime measures

| Class | params (defaults) | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|---|
| `AComponent` | `period` (20) | x | x | x | x | x | x | x |

### Directional components

| Class | params (defaults) | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|---|
| `BComponent` | `window` (5), `k` (1) | x | x | x | x | x | x | x |
## Variant patterns
"""

BUILT = """answer: built
class: VolumeMeanRatioComponent
settings: {"short_period": 5, "period": 30}
reason: no class averages several bars of volume.
table: Directional components
row: | `VolumeMeanRatioComponent` | `period` (30), `short_period` (1) | o | r | graded | ratio | 30 | volume | n |
classing: {"information": "volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "short volume mean over long"}

```python class
class VolumeMeanRatioComponent(SubStrategyComponent):
    pass
```

```python hand
def hand(df, params):
    return 1.0
```
"""


def test_parse_a_built_answer_and_refusals():
    a = B.parse(BUILT, CAT)
    assert a["answer"] == "built" and a["name"] == "VolumeMeanRatioComponent" and a["settings"]["short_period"] == 5
    assert a["table"] == "Directional components" and "def hand(df, params)" in a["hand"]
    assert B.parse("answer: exists\nclass: BComponent\nsettings: {\"window\": 3}\nreason: r", CAT)["name"] == "BComponent"
    assert B.parse("answer: cannot build\nreason: needs another coin", CAT)["answer"] == "cannot build"
    for bad, why in (("answer: exists\nclass: ZComponent\nsettings: {}\nreason: r", "not a class"),
                     ("answer: exists\nclass: BComponent\nsettings: {\"period\": 3}\nreason: r", "does not take"),
                     ("answer: maybe\nreason: r", "answer line"),
                     (BUILT.replace("settings: {", "settings: ["), "JSON"),
                     (BUILT.replace("table: Directional components", "table: Other"), "table line"),
                     (BUILT.replace("    pass", "    import os"), "import"),
                     (BUILT.replace('"method": "one rule"', '"method": "a guess"'), "classing: method"),
                     (BUILT.replace('"information": "volume"', '"information": "volume + rumours"'), "classing: information"),
                     ("\n".join(l for l in BUILT.splitlines() if not l.startswith("classing:")), "classing line")):
        with pytest.raises(ValueError, match=why):
            B.parse(bad, CAT)


def test_a_rebuild_never_deletes_the_module_code_after_its_class():
    """E34 (the operator, 2026-12-21): a class's source stops at the first top-level line that is not the class's, so a
    rebuilt class replaces its own lines only; a module-level constant, a function or a section comment after it stays
    (before: everything up to the next class was replaced, the helpers deleted)."""
    module = ("class AComponent(Base):\n    a = 1\n\n    def f(self):\n        return HELP\n\n\n"
              "# ==== the next section ====\n\nHELP = 3\n\n\ndef helper(x):\n    return x\n\n\n"
              "class BComponent(Base):\n    b = 1\n")
    assert B.class_source(module, "AComponent") == "class AComponent(Base):\n    a = 1\n\n    def f(self):\n        return HELP\n"
    rebuilt = B.with_class(module, "AComponent", "class AComponent(Base):\n    a = 2\n")
    assert rebuilt == module.replace("    a = 1\n\n    def f(self):\n        return HELP\n", "    a = 2\n")
    assert "HELP = 3" in rebuilt and "def helper(x):" in rebuilt and "# ==== the next section ====" in rebuilt
    assert B.class_source(module, "BComponent") == "class BComponent(Base):\n    b = 1\n"
    assert B.class_source(module, "CComponent") is None


def test_rebuilding_any_real_class_changes_only_that_class():
    """On the real components file: every class rebuilt from its own code as Python reads it (its `class` line to its
    last statement, what a builder's answer holds), plus one line, changes the file at that class only: the module-level
    code after it (constants, helper functions, section comments) stays byte for byte. Before E34 this deleted the
    helpers under GatedSmaTrendLongOnlyComponent, DistanceFromHighComponent and VolumeBelowAverageStreakComponent."""
    import ast
    module = B.COMPONENTS_FILE.read_text(encoding="utf-8")
    lines = module.split("\n")
    spans = {n.name: (n.lineno, n.end_lineno) for n in ast.parse(module).body if isinstance(n, ast.ClassDef)}
    assert len(spans) > 150
    for name, (first, last) in spans.items():
        code = "\n".join(lines[first - 1:last])                       # the class as Python reads it
        rebuilt = B.with_class(module, name, code + "\n    _rebuilt = True\n")
        want = "\n".join(lines[:last] + ["    _rebuilt = True"] + lines[last:])
        assert rebuilt == want, name


def test_the_files_a_build_writes():
    module = "x = 1\n\n\nclass AComponent(Base):\n    a = 1\n\n\nclass BComponent(Base):\n    b = 1\n"
    replaced = B.with_class(module, "AComponent", "class AComponent(Base):\n    a = 2\n")
    assert "a = 2" in replaced and "a = 1" not in replaced and "b = 1" in replaced
    added = B.with_class(module, "CComponent", "class CComponent(Base):\n    c = 1\n")
    assert B.classes_in(added) == ["AComponent", "BComponent", "CComponent"]
    row = "| `CComponent` | `n` (2) | x | x | x | x | x | x | x |"
    cat = B.with_count(B.with_row(CAT, "CComponent", "Regime measures", row), 3)
    lines = cat.splitlines()
    assert lines.index(row) == lines.index([l for l in lines if l.startswith("| `AComponent`")][0]) + 1
    assert cat.startswith("There are 3 classes.")
    again = B.with_row(cat, "CComponent", "Regime measures", row.replace("`n` (2)", "`n` (3)"))
    assert again.count("| `CComponent` |") == 1 and "`n` (3)" in again
    spec = B.spec_text("CComponent", {"n": 3}, "def hand(df, params):\n    return 0.0", before=[{}, {"n": 2}])
    assert 'SETTINGS = [{}, {"n": 2}, {"n": 3}]' in spec


def test_row_replaced_only_in_the_component_rows():
    """A class also named in a table before the component rows (the misleading names) keeps that line; its component
    row is the one replaced (night 8: the replace hit the misleading-names line, and the settings check then read
    the stale component row)."""
    cat = CAT.replace("## Component rows", "### Misleading names\n\n| Name | What |\n|---|---|\n"
                      "| `BComponent` | what it really is |\n\n## Component rows")
    row = "| `BComponent` | `window` (5), `k` (1), `source` (\"close\") | x | x | x | x | x | x | x |"
    out = B.with_row(cat, "BComponent", "Directional components", row)
    assert "| `BComponent` | what it really is |" in out and row in out
    assert out.count("| `BComponent` |") == 2
    assert B.catalogue_rows(out)["BComponent"] == {"window", "k", "source"}


def fake_files(tmp_path, monkeypatch):
    """The three files a build writes, in a fake repository; the journal and the note in a fake components folder."""
    repo = tmp_path / "repo"
    comp, cat, specs = repo / "c.py", repo / "catalogue.md", repo / "specs"
    specs.mkdir(parents=True)
    comp.write_text("x = 1\n\n\nclass AComponent(Base):\n    a = 1\n")
    cat.write_text(CAT)
    classing = repo / "classing.csv"
    classing.write_text("component,information,method,why\nAComponent,price,one rule,a\n")
    monkeypatch.setattr(B.IC, "CLASSING", classing)
    for k, v in {"REPO": repo, "COMPONENTS_FILE": comp, "CATALOGUE": cat, "SPECS": specs,
                 "ROOT": tmp_path / "components", "PENDING": tmp_path / "components" / "build_in_progress.json"}.items():
        monkeypatch.setattr(B, k, v)
    (tmp_path / "components").mkdir()
    return comp, cat, specs


ANSWER = {"name": "CComponent", "table": "Regime measures", "row": "| `CComponent` | `n` (2) | x | x | x | x | x | x | x |",
          "source": "class CComponent(Base):\n    c = 1\n", "settings": {"n": 2}, "hand": "def hand(df, params):\n    return 0.0"}
WISH = {"run": "x_run", "plan": "p_1h", "wish": "C", "usd": 0.3}


def test_a_failed_build_is_undone_and_leaves_no_note(tmp_path, monkeypatch):
    comp, cat, specs = fake_files(tmp_path, monkeypatch)
    before = comp.read_text(), cat.read_text()
    monkeypatch.setattr(B, "run", lambda cmd, cwd=None, timeout=0: (1, "FAIL hand computation"))
    ok, text = B.build(ANSWER, "python", WISH)
    assert not ok and "FAIL hand computation" in text
    assert (comp.read_text(), cat.read_text()) == before and not (specs / "CComponent.py").exists()
    assert not B.PENDING.exists()


def test_a_kept_build_leaves_no_note(tmp_path, monkeypatch):
    comp, cat, specs = fake_files(tmp_path, monkeypatch)
    monkeypatch.setattr(B, "run", lambda cmd, cwd=None, timeout=0: (0, "ok\n1 passed"))
    ok, _ = B.build(ANSWER, "python", WISH)
    assert ok and "class CComponent" in comp.read_text() and (specs / "CComponent.py").exists()
    assert not B.PENDING.exists()


def test_a_build_cut_short_is_undone_at_the_next_start(tmp_path, monkeypatch):
    comp, cat, specs = fake_files(tmp_path, monkeypatch)
    before = comp.read_text(), cat.read_text()

    def cut(cmd, cwd=None, timeout=0):          # the process stops during the checks (a restart)
        raise KeyboardInterrupt

    monkeypatch.setattr(B, "run", cut)
    with pytest.raises(KeyboardInterrupt):
        B.build(ANSWER, "python", WISH)
    assert "class CComponent" in comp.read_text() and B.PENDING.exists()      # left half-built, with its note
    line = B.undo_cut_build()
    assert (comp.read_text(), cat.read_text()) == before and not (specs / "CComponent.py").exists()
    assert not B.PENDING.exists() and B.undo_cut_build() is None
    assert line["answer"].startswith("a build cut short: undone (CComponent") and line["usd"] == 0.3
    logged = json.loads((tmp_path / "components" / "journal.jsonl").read_text().splitlines()[-1])
    assert logged["plan"] == "p_1h" and logged["run"] == "x_run"


def test_python_s_power_operator_survives_the_reading():
    a = B.parse(BUILT.replace("    pass", "    x = 2 ** 3"), CAT)
    assert "2 ** 3" in a["source"]


def test_answers_without_a_build(monkeypatch):
    replies = iter(["answer: exists\nclass: VolumeRatioComponent\nsettings: {\"period\": 20}\nreason: same measure",
                    "nonsense", "answer: cannot build\nreason: it needs the order book"])
    monkeypatch.setattr(B, "call", lambda model, system, request: (next(replies), 0.01))
    line, usd, attempts, _, built = B.answer_wish(("x_run", "p_1d", "VolumeRatio", "- ..."), "python", "m")
    assert line == 'exists: VolumeRatioComponent {"period": 20}' and attempts == 1 and built is None
    line, usd, attempts, _, _ = B.answer_wish(("x_run", "p_1d", "Book", "- ..."), "python", "m")
    assert line == "cannot build: it needs the order book" and attempts == 2 and usd == pytest.approx(0.02)


def test_a_build_undone_keeps_its_answers_and_checks(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "ROOT", tmp_path / "components")
    monkeypatch.setattr(B.W, "index_path", lambda root=None: tmp_path / "components" / "INDEX.md")
    log = ["## attempt 1\n\nanswer: built\n", "checks:\nFAIL real data {}: BTCUSD: 3 of 900 bars\n"]
    B.record(("x_run", "p_1d", "Lower Wick", "- ..."), "cannot build: no answer passed", 0.1, 5.0, 3, log, None)
    kept = tmp_path / "components" / "builds" / "not_built" / "x_run" / "p_1d" / "Lower_Wick" / "answer.md"
    assert "FAIL real data" in kept.read_text()
    assert "x_run | p_1d | Lower Wick | cannot build" in (tmp_path / "components" / "INDEX.md").read_text()


def test_a_spec_s_settings_are_read_with_its_comments():
    spec = 'CLASS = "X"\nSETTINGS = [{"period": 30}, {"period": 10}]   # the first is the defaults\n'
    assert B.spec_settings(spec) == [{"period": 30}, {"period": 10}]
    assert B.spec_settings('CLASS = "X"\nSETTINGS = [{}, {"n": 2}]  # a comment\n') == [{}, {"n": 2}]


def test_a_built_class_gets_its_classing_row(tmp_path, monkeypatch):
    """The operator, 2026-11-30 (topic 59): every new component gets its row in the components' classing
    (common/idea_category.md) as part of the build; undone with the build."""
    a = B.parse(BUILT, CAT)
    assert a["classing"]["component"] == "VolumeMeanRatioComponent" and a["classing"]["direction"] == "0"
    assert a["classing"]["information"] == "volume" and a["classing"]["source_of_return"] == "none (no direction)"
    text = "component,information,method,why\nAComponent,price,one rule,a\n"
    out = B.with_classing(text, {**a["classing"], "component": "AComponent", "information": "volume"})
    assert out == text, "an existing class keeps its row as it is (one row per class)"
    assert B.with_classing(text, a["classing"]).splitlines()[-1].startswith("VolumeMeanRatioComponent,volume,one rule")
    comp, cat, specs = fake_files(tmp_path, monkeypatch)
    before = B.IC.CLASSING.read_text()
    monkeypatch.setattr(B, "run", lambda cmd, cwd=None, timeout=0: (1, "FAIL"))     # the checks fail: all undone
    ok, _ = B.build({**ANSWER, "classing": {**a["classing"], "component": "CComponent"}}, "python", WISH)
    assert not ok and B.IC.CLASSING.read_text() == before
    monkeypatch.setattr(B, "run", lambda cmd, cwd=None, timeout=0: (0, "ok"))
    monkeypatch.setattr(B, "suite", lambda python: (True, "suite ok"))
    ok, _ = B.build({**ANSWER, "classing": {**a["classing"], "component": "CComponent"}}, "python", WISH)
    assert ok and "CComponent,volume,one rule" in B.IC.CLASSING.read_text()


def test_an_extended_class_keeps_its_row_and_its_new_setting_goes_in_the_per_setting_columns():
    """night20261203: r03 extended FallCloseLocationComponent (side) and its build replaced the class's row (counts 6
    -> 0, direction -1 -> +1, other words) and rewrote the file's line endings. The rule: one row per class; an
    extended class keeps its row; the new setting's effect goes in the per-setting columns; LF line endings."""
    cols = ("component,in_strategy_configs,in_regime_detector_configs,information,information_by_setting,reading,"
            "source_of_return,direction,direction_by_setting,source_by_setting,signal_form,method,why")
    text = (cols + "\r\nFallCloseLocationComponent,6,0,price,,move,by sign,-1,,,,several rules combined,"
            "today's fall times how low the close sits in the bar\r\n")
    model = {"component": "FallCloseLocationComponent", "in_strategy_configs": 0, "in_regime_detector_configs": 0,
             "information": "price + volume", "information_by_setting": "", "reading": "move", "source_of_return": "by sign",
             "direction": "+1", "direction_by_setting": "", "source_by_setting": "", "signal_form": "",
             "method": "several rules combined", "why": "the day's rise times how near the close is to the high"}
    old = 'class FallCloseLocationComponent(X):\n    def __init__(s):\n        s.parameters.get("vol_period")\n'
    new = B.new_settings_of(old, "FallCloseLocationComponent", {"vol_period": 30, "side": "up"})
    assert new == {"side": "up"}
    out = B.with_classing(text, model, new)
    assert "\r" not in out and out.count("FallCloseLocationComponent") == 1
    assert out.splitlines()[1] == ("FallCloseLocationComponent,6,0,price,side=up:+volume,move,by sign,-1,side=up:+1,,,"
                                   "several rules combined,today's fall times how low the close sits in the bar")
    assert B.with_classing(out, model, new) == out, "the same build again changes nothing"
    assert B.with_classing(text, {**model, "direction": "-1", "information": "price"}, new) == text.replace("\r\n", "\n")
    assert B.new_settings_of("", "FallCloseLocationComponent", {"side": "up"}) == {}, "a new class: no setting is new"


def test_a_limit_of_the_data_is_asked_again_once_the_data_changes(tmp_path, monkeypatch):
    """card, "A limit of the data" (session E, 2026-12-18): a "cannot build" the model calls a limit of the data carries
    the data's version; the wish is open again when the version differs, once (the new line wins); a limit of the
    method, a failed build and a line written before the rule are never reopened by it."""
    replies = iter(["answer: cannot build\nreason: a daily bar holds only the last hourly rate\nlimit: data",
                    "answer: cannot build\nreason: no exact formula\nlimit: method"])
    monkeypatch.setattr(B, "call", lambda model, system, request: (next(replies), 0.01))
    monkeypatch.setattr(B, "data_version", lambda: "aaaaaaaaaaaa")
    data_line, *_ = B.answer_wish(("x_run", "003-01_a_1d", "VolumeRatio", "- ..."), "python", "m")
    assert data_line == "cannot build: a daily bar holds only the last hourly rate [a limit of the data; data version aaaaaaaaaaaa]"
    method_line, *_ = B.answer_wish(("x_run", "012-01_b_1d", "VolumeRatio", "- ..."), "python", "m")
    assert method_line == "cannot build: no exact formula"
    run_with_wishes(tmp_path)
    index(tmp_path, f"x_run | 003-01_a_1d | VolumeRatio | {data_line}", f"x_run | 012-01_b_1d | VolumeRatio | {method_line}",
          "x_run | 012-01_b_1d | LowerWick | cannot build: no answer passed the checks after 3 attempts")
    assert W.open_wishes(["x_run"], tmp_path, version="aaaaaaaaaaaa") == []                 # the data as it was
    assert [w[1:3] for w in W.open_wishes(["x_run"], tmp_path, version="bbbbbbbbbbbb")] == [("003-01_a_1d", "VolumeRatio")]
    index(tmp_path, f"x_run | 003-01_a_1d | VolumeRatio | {data_line}", f"x_run | 012-01_b_1d | VolumeRatio | {method_line}",
          "x_run | 012-01_b_1d | LowerWick | cannot build: no answer passed the checks after 3 attempts",
          "x_run | 003-01_a_1d | VolumeRatio | exists: FundingRateComponent {}")             # answered again: closed
    assert W.open_wishes(["x_run"], tmp_path, version="bbbbbbbbbbbb") == []
    assert B.parse("answer: cannot build\nreason: r", CAT)["limit"] == "method"          # no limit line: read as method


def test_the_data_version_is_the_data_code_s(tmp_path):
    """common/data_available.md: the version of what the data gives a component is its code's: any byte changes it."""
    import lib
    a, b = tmp_path / "data_manager.py", tmp_path / "feed_registry.py"
    a.write_text("x = 1\n"); b.write_text("y = 2\n")
    v = lib.data_version([a, b])
    assert len(v) == 12 and v == lib.data_version([a, b])
    a.write_text("x = 2\n")
    assert lib.data_version([a, b]) != v
    assert len(lib.data_version()) == 12                                                    # today's, from the bot's files
