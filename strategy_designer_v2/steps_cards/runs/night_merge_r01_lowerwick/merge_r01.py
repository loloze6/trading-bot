"""One-off (runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md): loop20261203b_r01_run merged into the branch checked out, by
night_merge's rules, with one resolution decided and proven by hand: r02 (merged) and r01 both extended
LowerWickComponent with the same setting `base_period` (the mean bar range over the last base_period bars, bar t
included; same formula, proven bar by bar), and r01 also added `exclude_current`. The combined class is r01's (it reads
both runs' settings), so this side's version of that class and of its catalogue row are read as r01's before the
rules run; its classing row is merged by rule 4 (the per-setting rules joined). The class's spec is r01's, its
SETTINGS gaining r02's; its build record keeps both runs' records. `orchestration/common_record/INDEX.md` (one line per
common record, appended to by every run) is merged as night_merge's rule 2 merges the files sessions append to.

  python3 runs/night_merge_r01_lowerwick/merge_r01.py      (from the repository root, a clean tree)
"""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "orchestration" / "night_merge" / "helper"))
import night_merge as nm  # noqa: E402

BRANCH, CLS = "loop20261203b_r01_run", "LowerWickComponent"
SPEC = f"trading-bot/tests/built_components/{CLS}.py"
ANSWER = f"{nm.SC}/components/builds/{CLS}/answer.md"
RECORDS = f"{nm.SC}/orchestration/common_record/INDEX.md"
LINES = tuple(nm.LINES) + ((RECORDS,) if RECORDS not in nm.LINES else ())
root = nm.git("rev-parse", "--show-toplevel").strip()


def block(text, name):
    return dict(nm.units(text)).get(name)


def row_of(text, start):
    return next((l for l in text.splitlines(keepends=True) if l.startswith(start)), None)


def with_theirs(path, ours, theirs):
    """ours with its version of the combined class read as theirs (r01's)."""
    if path == nm.COMPONENTS:
        return ours.replace(block(ours, CLS), block(theirs, CLS))
    start = f"| `{CLS}` |"
    return ours.replace(row_of(ours, start), row_of(theirs, start))


def without(text):
    """text without the combined class's block (the class decided by hand, checked on its own)."""
    b = block(text, CLS)
    return text.replace(b, "") if b else text


def settings(text):
    return json.loads(re.search(r"^SETTINGS = (.*)$", text, re.M).group(1))


if nm.git("status", "--porcelain", "--untracked-files=no", root=root).strip():
    sys.exit("the working tree has changes")
subprocess.run(["git", "fetch", "-q", "origin", BRANCH], cwd=root, check=True)
subprocess.run(["git", "merge", "--no-ff", "--no-commit", "FETCH_HEAD"], cwd=root, capture_output=True)
conflicted = [l for l in nm.git("diff", "--name-only", "--diff-filter=U", root=root).splitlines() if l]
faults = []
for path in conflicted:
    if path.startswith(nm.VERSIONS):
        continue                                       # rule 7: the branch's versions are not taken (below)
    base, ours, theirs = (nm.stage(n, path, root) for n in (1, 2, 3))
    real_ours = ours
    if path in (nm.COMPONENTS, nm.CATALOGUE):
        ours = with_theirs(path, ours, theirs)
    if path == nm.COMPONENTS:
        # night_merge's checks on the three real sides, the decided class set apart; that class must be r01's exactly
        merged, f = nm.merge_python(base, ours, theirs)
        f += nm.union_faults(path, *(without(x) for x in (base, real_ours, theirs, merged)))
        f += [x for x in nm.union_faults(path, merged, merged, merged, merged) if not x.startswith("line ")]  # parses, each class once
        f += [] if block(merged, CLS) == block(theirs, CLS) else [f"{CLS} is not r01's"]
    elif path in LINES:
        if path == nm.CATALOGUE:
            base, ours, theirs = (nm.COUNT.sub("There are N classes", x) for x in (base, ours, theirs))
        merged, f = nm.merge_lines(base, ours, theirs)
        f += nm.union_faults(path, base, ours, theirs, merged)
    elif path == nm.CLASSING:
        merged, f = nm.merge_rows(base, ours, theirs)
    elif path == nm.BOOKS:
        merged, f = nm.merge_books(base, ours, theirs)
    elif nm.derived(path):
        merged, f = ours, []
    elif path == SPEC:
        st, so = settings(theirs), settings(ours)
        merged = re.sub(r"^SETTINGS = .*$", "SETTINGS = " + json.dumps(st + [s for s in so if s not in st]), theirs,
                        count=1, flags=re.M)
        f = []
    elif path == ANSWER:
        merged = (ours.rstrip("\n") + f"\n\n---\n\n# The same setting (base_period) built by {BRANCH}, with "
                  f"exclude_current (kept by the merge; the class kept is this one, r01's, which reads both runs' "
                  f"settings: runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md)\n\n" + theirs)
        f = []
    else:
        f = ["a conflict no rule covers"]
    faults += [f"{path}: {x}" for x in f]
    if not f:
        (Path(root) / path).write_text(merged)
        nm.git("add", path, root=root)
for prefix in nm.VERSIONS:                             # rule 7: this side's versions kept; the branch's added files leave
    if nm.git("ls-files", "--", prefix, root=root).strip():
        nm.git("restore", "--source=HEAD", "--staged", "--worktree", "--", prefix, root=root)
cat = Path(root) / nm.CATALOGUE
if not faults:
    cat.write_text(nm.with_count(cat.read_text(), (Path(root) / nm.COMPONENTS).read_text()))
    nm.git("add", nm.CATALOGUE, root=root)
if faults:
    nm.git("merge", "--abort", check=False, root=root)
    sys.exit("NOT merged:\n" + "\n".join(faults))
nm.git("commit", "-q", "-m", f"Merge night branch {BRANCH} (night_merge's rules, {len(conflicted)} conflicts; {CLS}: r02 "
       f"and r01 added the same setting base_period, r01 also exclude_current; the class kept is r01's, proven: "
       f"runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md)\n\n"
       "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
       "Claude-Session: https://claude.ai/code/session_012maTgUHncr2vdwodiusG4u", root=root)
print(f"{BRANCH}: merged ({len(conflicted)} conflicts: {', '.join(Path(c).name for c in conflicted)})")
