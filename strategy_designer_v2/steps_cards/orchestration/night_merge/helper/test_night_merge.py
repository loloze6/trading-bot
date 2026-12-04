"""Tests of night_merge on a throwaway repository: two sessions append to the shared files from the same base."""
import json, subprocess, sys
from pathlib import Path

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
