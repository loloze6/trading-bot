"""Tests of night_merge on a throwaway repository: two sessions append to the shared files from the same base."""
import json, re, subprocess, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import night_merge as nm  # noqa: E402

PY = nm.COMPONENTS
IDX = nm.LINES[3]


def g(root, *a):
    subprocess.run(["git", *a], cwd=root, check=True, capture_output=True)


def repo(tmp_path):
    r = tmp_path / "repo"
    for path, text in ((PY, "class A:\n    pass\n"), (IDX, "001_a: x\n"), (nm.BOOKS, json.dumps([{"key": "k0"}])),
                       (f"{nm.REGISTER}/register/INDEX.md", "page\n"), ("other.md", "one\n")):
        (r / path).parent.mkdir(parents=True, exist_ok=True)
        (r / path).write_text(text)
    g(r, "init", "-q", "-b", "work"); g(r, "-c", "user.email=t@t", "-c", "user.name=t", "add", "-A")
    g(r, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q", "-m", "base")
    g(r, "config", "user.email", "t@t"); g(r, "config", "user.name", "t")
    for b, cls, line, key in (("s1", "B", "002_b: y", "k1"), ("s2", "C", "002_c: z", "k2")):
        g(r, "checkout", "-q", "-b", b, "work")
        (r / PY).write_text((r / PY).read_text() + f"\n\nclass {cls}:\n    pass\n")
        (r / IDX).write_text((r / IDX).read_text() + line + "\n")
        books = json.loads((r / nm.BOOKS).read_text()) + [{"key": key}]
        (r / nm.BOOKS).write_text(json.dumps(books))
        (r / f"{nm.REGISTER}/register/INDEX.md").write_text(f"page {b}\n")
        g(r, "commit", "-qam", b)
    g(r, "checkout", "-q", "work")
    return r


def test_two_sessions_merge_by_rule(tmp_path):
    r = repo(tmp_path)
    for b in ("s1", "s2"):
        faults, conflicted = nm.merge_branch(b, str(r))
        assert faults == [], faults
    text = (r / PY).read_text()
    assert [l for l in text.splitlines() if l.startswith("class")] == ["class A:", "class B:", "class C:"]
    assert (r / IDX).read_text().splitlines() == ["001_a: x", "002_b: y", "002_c: z"]
    assert [x["key"] for x in json.loads((r / nm.BOOKS).read_text())] == ["k0", "k1", "k2"]


def test_a_conflict_no_rule_covers_stops_the_merge(tmp_path):
    r = repo(tmp_path)
    for b, text in (("s1", "two\n"), ("s2", "three\n")):
        g(r, "checkout", "-q", b); (r / "other.md").write_text(text); g(r, "commit", "-qam", "other")
    g(r, "checkout", "-q", "work")
    assert nm.merge_branch("s1", str(r))[0] == []
    faults, _ = nm.merge_branch("s2", str(r))
    assert faults == ["other.md: a conflict no rule covers"]
    assert subprocess.run(["git", "status", "--porcelain"], cwd=r, capture_output=True, text=True).stdout == ""   # aborted


def test_python_is_merged_class_by_class():
    base = "import x\n\n\nclass A:\n    pass\n"
    ours = base + "\n\nclass B:\n    pass\n"
    theirs = base.replace("    pass", "    y = 1") + "\n\nclass C:\n    pass\n"       # changes A, adds C
    merged, faults = nm.merge_python(base, ours, theirs)
    assert faults == [] and "    y = 1" in merged
    assert [l for l in merged.splitlines() if l.startswith("class")] == ["class A:", "class B:", "class C:"]
    _, faults = nm.merge_python(base, base.replace("pass", "z = 2"), base.replace("pass", "z = 3"))
    assert faults == ["block changed on both sides: A"]


def test_lines_inserted_on_both_sides_are_kept_and_a_line_changed_on_both_sides_stops():
    merged, faults = nm.merge_lines("a\nz\n", "a\nb\nz\n", "a\nc\nz\n")
    assert merged == "a\nb\nc\nz\n" and faults == []
    _, faults = nm.merge_lines("n = 116\n", "n = 118\n", "n = 117\n")
    assert faults and faults[0].startswith("both sides changed the same lines")
    assert nm.with_count("There are 116 classes.", "class A(X):\nclass B(X):\n") == "There are 2 classes."
    assert nm.with_count("There are N classes.", "class A(X):\n") == "There are 1 classes."     # the merge's placeholder
    assert any("line lost" in f for f in nm.union_faults("i.md", "a\n", "a\nb\n", "a\nc\n", "a\nb\n"))


def test_brief_numbers_used_twice_are_reported(tmp_path):
    d = tmp_path / nm.SC / "01_brief" / "briefs"
    d.mkdir(parents=True)
    for n in ("031_a.md", "031_b.md", "032_c.md", "INDEX.md"):
        (d / n).write_text("x")
    assert nm.brief_number_clashes(tmp_path) == {"031": ["031_a", "031_b"]}


def test_register_files_derived_from_its_inputs():
    assert nm.derived(f"{nm.REGISTER}/register/matrix.csv") and nm.derived(f"{nm.REGISTER}/register/comparisons/x.json")
    assert not nm.derived(nm.BOOKS) and not nm.derived(f"{nm.REGISTER}/register/held.json")
    assert not nm.derived(f"{nm.REGISTER}/register/returns/a.csv.gz") and not nm.derived("other.md")


def test_changes_on_neighbouring_lines_both_kept():
    # night 7: two sessions changed two neighbouring catalogue rows; git makes one hunk of them, the rule keeps both
    base = "| `A` | 1 |\n| `B` | 1 |\n| `C` | 1 |\n"
    ours = base.replace("| `A` | 1 |", "| `A` | 2 |")
    theirs = base.replace("| `B` | 1 |", "| `B` | 3 |")
    merged, faults = nm.merge_lines(base, ours, theirs)
    assert faults == [] and merged == "| `A` | 2 |\n| `B` | 3 |\n| `C` | 1 |\n"
    _, faults = nm.merge_lines(base, base.replace("| `B` | 1 |", "| `B` | 2 |"), theirs)
    assert faults and "both sides changed the same lines" in faults[0]


def test_the_same_change_on_both_sides_is_kept_once():
    # night 8: two sessions took the same fix of one catalogue row, and one of them changed the row next to it
    base = "| `A` | 1 |\n| `B` | 1 |\n| `C` | 1 |\n"
    fixed = base.replace("| `B` | 1 |", "| `B` | 2 |")
    merged, faults = nm.merge_lines(base, fixed, fixed.replace("| `C` | 1 |", "| `C` | 3 |"))
    assert faults == [] and merged == "| `A` | 1 |\n| `B` | 2 |\n| `C` | 3 |\n"


def test_the_classing_is_merged_by_class_and_an_extended_class_row_merged():
    """night20261203: r04's merge stopped on common/idea_category_components.csv (a conflict no rule covered). One row
    per class: new rows from both sides kept, a row one side changed taken, an extended class's per-setting rules
    joined; a column both sides changed differently stops; LF line endings."""
    head = "component,in_strategy_configs,direction,direction_by_setting,why\r\n"
    base = head + "A,6,-1,,a\r\nB,4,0,,b\r\nC,1,+1,,c\r\n"
    ours = (head + "A,6,-1,side=up:+1,a\r\nB,4,0,,b\r\nC,1,+1,,c\r\nN1,0,+1,,n1\r\n").replace("\r\n", "\n")
    theirs = head + "A,6,-1,extreme=low:-1,a\r\nB,5,0,,b\r\nN2,0,0,,n2\r\n"      # C removed, B's count changed
    text, faults = nm.merge_rows(base, ours, theirs)
    assert faults == [] and "\r" not in text
    assert text.splitlines()[1:] == ["A,6,-1,side=up:+1;extreme=low:-1,a", "B,5,0,,b", "N1,0,+1,,n1", "N2,0,0,,n2"]
    text, faults = nm.merge_rows(base, ours.replace("A,6,-1,", "A,0,+1,"), theirs)   # the r03 case: ours replaced A's
    assert faults == [] and "A,0,+1,side=up:+1;extreme=low:-1,a" in text                # count and direction, theirs not
    _, faults = nm.merge_rows(base, ours.replace("A,6,", "A,0,"), theirs.replace("A,6,", "A,7,"))
    assert faults == ["row A: column in_strategy_configs changed on both sides ('0', '7')"]
    _, faults = nm.merge_rows(base, head + "A,6,-1,,x\n", head + "A,6,-1,,y\n")
    assert faults == ["row A: column why changed on both sides ('x', 'y')"]


def test_a_branch_s_portfolio_versions_are_not_taken(tmp_path):
    r = repo(tmp_path)
    v = f"{nm.VERSIONS[0]}v9/portfolio.json"
    for b in ("s1", "s2"):                                    # each run built its own v9 on its branch
        g(r, "checkout", "-q", b)
        (r / v).parent.mkdir(parents=True, exist_ok=True)
        (r / v).write_text(f"{b}\n")
        gz = r / f"{nm.VERSIONS[1]}v9/contributions.csv.gz"      # a compressed file both built: never read as text
        gz.parent.mkdir(parents=True, exist_ok=True)
        gz.write_bytes(b"\x1f\x8b\x08" + b.encode())
        g(r, "add", "-A"); g(r, "commit", "-qm", "version")
    g(r, "checkout", "-q", "work")
    assert nm.merge_branch("s1", str(r))[0] == []
    assert not (r / v).exists()                               # the branch's version is not taken
    (r / v).parent.mkdir(parents=True, exist_ok=True)
    (r / v).write_text("built by the merge\n")               # what update.py writes after the merge
    gz = r / f"{nm.VERSIONS[1]}v9/contributions.csv.gz"
    gz.parent.mkdir(parents=True, exist_ok=True)
    gz.write_bytes(b"\x1f\x8b\x08merge")
    g(r, "add", "-A"); g(r, "commit", "-qm", "update.py")
    assert nm.merge_branch("s2", str(r))[0] == []             # no conflict on v9
    assert (r / v).read_text() == "built by the merge\n"
    assert gz.read_bytes() == b"\x1f\x8b\x08merge"


def test_the_common_records_index_is_merged_line_by_line(tmp_path):
    """Two runs each add a common record's line at the same place of its index (loop20261203b_r01_run's merge
    stopped there): both kept, this side's first."""
    r = repo(tmp_path)
    rec = f"{nm.SC}/orchestration/common_record/INDEX.md"
    (r / rec).parent.mkdir(parents=True, exist_ok=True)
    (r / rec).write_text("a_run/x_1d: done\nz_run/y_1d: done\n"); g(r, "add", "-A"); g(r, "commit", "-qm", "records")
    for b, line in (("s1", "m_run/p_1d: done"), ("s2", "n_run/q_1d: done")):
        g(r, "checkout", "-q", b); g(r, "merge", "-q", "work")
        (r / rec).write_text(f"a_run/x_1d: done\n{line}\nz_run/y_1d: done\n"); g(r, "commit", "-qam", b + " record")
    g(r, "checkout", "-q", "work")
    for b in ("s1", "s2"):
        assert nm.merge_branch(b, str(r))[0] == []
    assert (r / rec).read_text().splitlines() == ["a_run/x_1d: done", "m_run/p_1d: done", "n_run/q_1d: done",
                                                  "z_run/y_1d: done"]


def test_rule9_an_index_both_sides_changed_keeps_one_line_per_record(tmp_path):
    """data-hourly-9-coins (2026-12-05): both sides rewrote records of the same step folder's index; git kept a record's
    old and new lines. Merged record by record: each record once, from the side that changed it; a new record kept."""
    r = repo(tmp_path)
    idx = f"{nm.SC}/04_backtest/x_run/common/backtests/INDEX.md"
    (r / idx).parent.mkdir(parents=True, exist_ok=True)
    (r / idx).write_text("a_1h: ran 289\nb_1h: ran 289\nc_1h: ran 285\n"); g(r, "add", "-A"); g(r, "commit", "-qm", "index")
    for b, text in (("s1", "a_1h: ran 291\nb_1h: ran 289\nc_1h: ran 285\n"),
                    ("s2", "a_1h: ran 289\nb_1h: ran 444\nc_1h: ran 285\nd_1h: ran 433\n")):
        g(r, "checkout", "-q", b); g(r, "merge", "-q", "work")
        (r / idx).write_text(text); g(r, "commit", "-qam", b + " index")
    g(r, "checkout", "-q", "work")
    for b in ("s1", "s2"):
        assert nm.merge_branch(b, str(r))[0] == []
    assert (r / idx).read_text().splitlines() == ["a_1h: ran 291", "b_1h: ran 444", "c_1h: ran 285", "d_1h: ran 433"]


def test_rule9_a_record_both_sides_changed_differently_stops_the_merge(tmp_path):
    r = repo(tmp_path)
    idx = f"{nm.SC}/orchestration/common_record/INDEX.md"
    (r / idx).parent.mkdir(parents=True, exist_ok=True)
    (r / idx).write_text("# Common records\n\na_run/x_1d: 16 coins\n"); g(r, "add", "-A"); g(r, "commit", "-qm", "records")
    for b, text in (("s1", "a_run/x_1d: 25 coins, 391\n"), ("s2", "a_run/x_1d: 25 coins, 444\n")):
        g(r, "checkout", "-q", b); g(r, "merge", "-q", "work")
        (r / idx).write_text("# Common records\n\n" + text); g(r, "commit", "-qam", b)
    g(r, "checkout", "-q", "work")
    assert nm.merge_branch("s1", str(r))[0] == []
    faults = nm.merge_branch("s2", str(r))[0]
    assert faults and "record a_run/x_1d: both sides changed it differently" in faults[0]
    assert (r / idx).read_text() == "# Common records\n\na_run/x_1d: 25 coins, 391\n"     # the merge aborted


def test_rule9_merge_keyed():
    base, ours, theirs = "# h\n\nb: 1\nc: 1\n", "# h\n\nb: 2\nc: 1\n", "# h\n\na: 1\nb: 1\nc: 1\n"
    assert nm.merge_keyed(base, ours, theirs) == ("# h\n\na: 1\nb: 2\nc: 1\n", [])     # ours' change, theirs' new record
    assert nm.merge_keyed("b: 1\n", "b: 2\n", "")[1] == ["record b: both sides changed it differently"]  # changed, removed
    assert nm.merge_keyed("b: 1\nc: 1\n", "b: 1\nc: 1\n", "c: 1\n") == ("c: 1\n", [])   # a record one side removed goes
    assert nm.merge_keyed("z: 1\na: 1\n", "z: 2\na: 1\n", "z: 1\na: 1\nm: 1\n")[0] == "z: 2\na: 1\nm: 1\n"   # order kept
    assert nm.merge_keyed("a: 1\n", "a: 1\nprose without a key\n", "a: 1\n") is None    # not an index of records
    assert nm.keyed("a: 1\na: 2\n") is None                                                # a record listed twice


# --- rule 8: an existing class both sides changed differently (the operator, 2026-12-04) ----------------------------------

def klass(body):
    """A component class reading its settings with parameters.get; the value is body's expression of the close c."""
    return ("class W(Base):\n"
            "    def __init__(self, parameters):\n"
            "        self.parameters = parameters\n"
            + "".join(f"        self.{k} = parameters.get(\"{k}\", {v})\n" for k, v in body[1].items())
            + "        assert set(parameters) <= set(" + repr(sorted(body[1])) + ")\n"
            "    def get_required_periods(self):\n        return 1\n"
            "    def is_ready(self):\n        return True\n"
            "    def update(self, d):\n        self.c = float(d['close'].iloc[-1])\n"
            "    def raw_value(self):\n        c = self.c\n"
            + "".join(f"        {k} = self.{k}\n" for k in body[1])
            + "        return " + body[0] + "\n")


HEAD = "class Base:\n    pass\n\n\n"


def rule8_repo(tmp_path, ours, theirs, ours_cfg=None, theirs_cfg=None):
    """A base class W reading `k`; each side changes it and may add a config using it, its spec and its build record."""
    r = tmp_path / "repo"
    data = tmp_path / "data"; data.mkdir()
    for coin in ("AAA", "XLM"):                               # XLM: a final coin, never read
        (data / f"kraken_{coin}USD_1d.csv").write_text("timestamp,open,high,low,close\n" + "".join(
            f"2020-01-{d:02d},1,2,0.5,{d + (1000 if coin == 'XLM' else 0)}\n" for d in range(1, 21)))
    spec = f"{nm.SPECS}W.py"
    ans = f"{nm.BUILDS}W/answer.md"
    files = {PY: HEAD + klass(("c * k", {"k": 1})), spec: "CLASS = 'W'\nSETTINGS = [{}]\n", ans: "base build\n",
             nm.CATALOGUE: "There are 2 classes.\n| `W` | base |\n"}
    for path, text in files.items():
        (r / path).parent.mkdir(parents=True, exist_ok=True)
        (r / path).write_text(text)
    g(r, "init", "-q", "-b", "work"); g(r, "config", "user.email", "t@t"); g(r, "config", "user.name", "t")
    g(r, "add", "-A"); g(r, "commit", "-q", "-m", "base")
    for b, side, cfg in (("s1", ours, ours_cfg), ("s2", theirs, theirs_cfg)):
        g(r, "checkout", "-q", "-b", b, "work")
        (r / PY).write_text(HEAD + klass(side))
        (r / spec).write_text(f"CLASS = 'W'\nSETTINGS = {json.dumps([{}] + ([cfg] if cfg else []))}\n# {b}'s hand\n")
        (r / ans).write_text(f"{b}'s build\n")
        (r / nm.CATALOGUE).write_text(f"There are 2 classes.\n| `W` | {b} |\n")
        if cfg:
            (r / f"{b}_1d_config.json").write_text(json.dumps(
                {"components": [{"class": "strategies.strategy_components.W", "params": cfg}]}))
        g(r, "add", "-A"); g(r, "commit", "-qm", b)
    g(r, "checkout", "-q", "work")
    assert nm.merge_branch("s1", str(r))[0] == []
    return r, data


def test_rule8_the_class_reading_every_setting_of_the_other_is_kept_when_its_values_are_the_same(tmp_path, monkeypatch):
    """The LowerWick case in small: this side added `m`, the branch added `m` and `e` (its class reads both); the
    branch's class gives the class before both's values on the configs from before (the defaults), this side's class's
    on this side's own config: the branch's class is kept, the specs' SETTINGS joined, both build records kept."""
    r, data = rule8_repo(tmp_path, ("c * k * m", {"k": 1, "m": 1}), ("c * k * m + e", {"k": 1, "m": 1, "e": 0}),
                         ours_cfg={"m": 2}, theirs_cfg={"m": 3, "e": 1})
    monkeypatch.setattr(nm, "DATA", data)
    faults, conflicted = nm.merge_branch("s2", str(r))
    assert faults == [], faults
    assert dict(nm.units((r / PY).read_text()))["W"].strip() == klass(("c * k * m + e", {"k": 1, "m": 1, "e": 0})).strip()
    spec = (r / f"{nm.SPECS}W.py").read_text()
    assert 'SETTINGS = [{}, {"m": 3, "e": 1}, {"m": 2}]' in spec and "# s2's hand" in spec
    ans = (r / f"{nm.BUILDS}W/answer.md").read_text()
    assert ans.startswith("s1's build\n") and ans.endswith("s2's build\n")
    assert "| `W` | s2 |" in (r / nm.CATALOGUE).read_text() and "| `W` | s1 |" not in (r / nm.CATALOGUE).read_text()
    assert "rule 8: W, the branch's kept" in subprocess.run(["git", "log", "-1", "--format=%s"], cwd=r,
                                                            capture_output=True, text=True).stdout


def test_rule8_same_settings_keep_the_version_already_merged(tmp_path, monkeypatch):
    """The FallCloseLocation case in small: both added the same setting, written differently, same values."""
    r, data = rule8_repo(tmp_path, ("c * k * m", {"k": 1, "m": 1}), ("m * c * k", {"k": 1, "m": 1}),
                         theirs_cfg={"m": 2})
    monkeypatch.setattr(nm, "DATA", data)
    assert nm.merge_branch("s2", str(r))[0] == []
    assert dict(nm.units((r / PY).read_text()))["W"].strip() == klass(("c * k * m", {"k": 1, "m": 1})).strip()


def test_rule8_a_difference_on_a_config_stops_the_merge(tmp_path, monkeypatch):
    """The branch's class reads every setting of this side's but gives other values on this side's own config (the
    values that side's results were computed with): stop."""
    r, data = rule8_repo(tmp_path, ("c * k * m", {"k": 1, "m": 1}), ("c * k + m + e", {"k": 1, "m": 0, "e": 0}),
                         ours_cfg={"m": 2})
    monkeypatch.setattr(nm, "DATA", data)
    faults, _ = nm.merge_branch("s2", str(r))
    assert any("W: changed on both sides; the branch's class reads every setting of the other but gives other values"
               in f and '{"m": 2} against this side\'s class: 19' in f for f in faults), faults        # 19 of AAA's 20 bars (c * 2 = c + 2 at c = 2); XLM never read
    assert "block changed on both sides: W" in "".join(faults)
    assert subprocess.run(["git", "status", "--porcelain"], cwd=r, capture_output=True, text=True).stdout == ""


def test_rule8_neither_side_reading_every_setting_of_the_other_stops_the_merge(tmp_path, monkeypatch):
    r, data = rule8_repo(tmp_path, ("c * k * m", {"k": 1, "m": 1}), ("c * k + e", {"k": 1, "e": 0}))
    monkeypatch.setattr(nm, "DATA", data)
    faults, _ = nm.merge_branch("s2", str(r))
    assert any("neither side's class reads every setting of the other (this side ['k', 'm'], the branch ['e', 'k'])"
               in f for f in faults), faults


REAL = (   # (the working branch before the hand merge, the run's branch head, the class, the hand merge's commit)
    ("adabba7c723", "01a4da698d3", "FallCloseLocationComponent", "4f39690b84a"),   # night20261203_r02_run (r03's kept)
    ("2f9eae86540", "88aaca714fb", "LowerWickComponent", "ff3e5ec4abe"),           # loop20261203b_r01_run (r01's kept)
)


@pytest.mark.parametrize("before,branch,cls,hand", REAL)
def test_rule8_replays_the_two_real_cases_to_the_class_the_hand_resolution_kept(tmp_path, monkeypatch, before, branch,
                                                                                 cls, hand):
    """Both real merges replayed from their commits (`runs/MERGE_MECHANICS_BUILD_RUN.md`) on the daily bars of every
    non-final coin: merged by rule, the class, its spec's SETTINGS, its catalogue row and its classing row those of the
    hand merge."""
    root = Path(__file__).resolve().parents[5]
    have = all(subprocess.run(["git", "cat-file", "-e", f"{c}^{{commit}}"], cwd=root).returncode == 0
               for c in (before, branch, hand))
    data = root / "trading-bot" / "local_data"
    if not have or not list(data.glob("kraken_*USD_1d.csv")):
        pytest.skip("the real cases' commits (a full clone) and the daily bars are needed")
    if subprocess.run(["git", "merge-base", before, branch], cwd=root, capture_output=True).returncode != 0:
        pytest.skip(f"no merge base of {before} and {branch} in this clone (a shallow clone): the replay needs their "
                    f"common history")
    wt = tmp_path / "wt"
    subprocess.run(["git", "worktree", "add", "-q", "--detach", str(wt), before], cwd=root, check=True)
    try:
        # The identity through the environment only: `git config` in a worktree writes the real repository's shared
        # config (it once left the working branch committing as t@t, 2026-12-04).
        for k, v in (("GIT_AUTHOR_NAME", "t"), ("GIT_AUTHOR_EMAIL", "t@t"), ("GIT_COMMITTER_NAME", "t"),
                     ("GIT_COMMITTER_EMAIL", "t@t")):
            monkeypatch.setenv(k, v)
        monkeypatch.setattr(nm, "DATA", data)
        faults, _ = nm.merge_branch(branch, str(wt))
        assert faults == [], faults
        show = lambda ref, p: subprocess.run(["git", "show", f"{ref}:{p}"], cwd=root, capture_output=True,
                                             text=True).stdout
        assert dict(nm.units((wt / PY).read_text()))[cls] == dict(nm.units(show(hand, PY)))[cls]
        settings = lambda t: re.search(r"^SETTINGS = (.*)$", t, re.M).group(1)
        spec = f"{nm.SPECS}{cls}.py"
        assert json.loads(settings((wt / spec).read_text())) == json.loads(settings(show(hand, spec)))
        row = lambda t: nm.row_of(t, f"| `{cls}` |")
        assert row((wt / nm.CATALOGUE).read_text()) == row(show(hand, nm.CATALOGUE))
        classing = lambda t: nm.row_of(t, f"{cls},")
        assert classing((wt / nm.CLASSING).read_text()) == classing(show(hand, nm.CLASSING))
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", str(wt)], cwd=root)


def test_the_code_beside_the_versions_is_merged_as_any_file(tmp_path):
    r = repo(tmp_path)
    code = f"{nm.VERSIONS[1]}helper/analyse_portfolio.py"
    g(r, "checkout", "-q", "s1")
    (r / code).parent.mkdir(parents=True, exist_ok=True)
    (r / code).write_text("NO_BOX = ('regime not ready', 'regime unknown')\n")
    (r / f"{nm.VERSIONS[1]}v9").mkdir(parents=True, exist_ok=True)
    (r / f"{nm.VERSIONS[1]}v9/analysis.md").write_text("the branch's analysis\n")
    g(r, "add", "-A"); g(r, "commit", "-qm", "code and a version")
    g(r, "checkout", "-q", "work")
    assert nm.merge_branch("s1", str(r))[0] == []
    assert (r / code).read_text() == "NO_BOX = ('regime not ready', 'regime unknown')\n"   # the code is taken
    assert not (r / f"{nm.VERSIONS[1]}v9/analysis.md").exists()                            # the version is not
    assert nm.is_version(f"{nm.VERSIONS[0]}v12/portfolio.json") and nm.is_version(f"{nm.VERSIONS[1]}INDEX.md")
    assert not nm.is_version(f"{nm.VERSIONS[1]}card.md") and not nm.is_version(code)
