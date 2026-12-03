"""One-off (runs/NIGHT_MERGE_FIXES_RUN.md): night20261203_r02_run merged into the branch checked out, by night_merge's
rules, with one resolution decided and proven by hand: r02 and r03 both added the setting `side` ("down" default,
"up" its mirror) to FallCloseLocationComponent; the combined class is the one already merged (r03's), so r02's version
of that class, of its catalogue row and of its classing row is read as this side's before the rules run. The class's
spec keeps this side's hand computation and gains r02's setting; its build record keeps both runs' records.

  python3 runs/night_merge_fixes/merge_r02.py      (from the repository root, a clean tree)
"""
import re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "orchestration" / "night_merge" / "helper"))
import night_merge as nm  # noqa: E402

BRANCH, CLS = "night20261203_r02_run", "FallCloseLocationComponent"
SPEC = f"trading-bot/tests/built_components/{CLS}.py"
ANSWER = f"{nm.SC}/components/builds/{CLS}/answer.md"
root = nm.git("rev-parse", "--show-toplevel").strip()


def block(text, name):
    return dict(nm.units(text)).get(name)


def row_of(text, start):
    return next((l for l in text.splitlines(keepends=True) if l.startswith(start)), None)


def with_ours(path, ours, theirs):
    """theirs with its version of the combined class read as ours."""
    if path == nm.COMPONENTS:
        return theirs.replace(block(theirs, CLS), block(ours, CLS))
    start = f"| `{CLS}` |" if path == nm.CATALOGUE else f"{CLS},"
    return theirs.replace(row_of(theirs, start), row_of(ours, start))


if nm.git("status", "--porcelain", "--untracked-files=no", root=root).strip():
    sys.exit("the working tree has changes")
subprocess.run(["git", "fetch", "-q", "origin", BRANCH], cwd=root, check=True)
subprocess.run(["git", "merge", "--no-ff", "--no-commit", "FETCH_HEAD"], cwd=root, capture_output=True)
conflicted = [l for l in nm.git("diff", "--name-only", "--diff-filter=U", root=root).splitlines() if l]
faults = []
for path in conflicted:
    base, ours, theirs = (nm.stage(n, path, root) for n in (1, 2, 3))
    if path in (nm.COMPONENTS, nm.CATALOGUE, nm.CLASSING):
        theirs = with_ours(path, ours, theirs)
    if path == nm.COMPONENTS or path in nm.LINES:
        if path == nm.CATALOGUE:
            base, ours, theirs = (nm.COUNT.sub("There are N classes", x) for x in (base, ours, theirs))
        merged, f = (nm.merge_python if path == nm.COMPONENTS else nm.merge_lines)(base, ours, theirs)
        f += nm.union_faults(path, base, ours, theirs, merged)
    elif path == nm.CLASSING:
        merged, f = nm.merge_rows(base, ours, theirs)
    elif path == nm.BOOKS:
        merged, f = nm.merge_books(base, ours, theirs)
    elif nm.derived(path):
        merged, f = ours, []
    elif path == SPEC:
        so = eval(re.search(r"^SETTINGS = (.*)$", ours, re.M).group(1))
        st = eval(re.search(r"^SETTINGS = (.*)$", theirs, re.M).group(1))
        import json
        merged = re.sub(r"^SETTINGS = .*$", "SETTINGS = " + json.dumps(so + [s for s in st if s not in so]), ours,
                        count=1, flags=re.M)
        f = []
    elif path == ANSWER:
        merged = (ours.rstrip("\n") + f"\n\n---\n\n# The same setting built by {BRANCH} (kept by the merge; the class "
                  f"kept is the one above: runs/NIGHT_MERGE_FIXES_RUN.md)\n\n" + theirs)
        f = []
    else:
        f = ["a conflict no rule covers"]
    faults += [f"{path}: {x}" for x in f]
    if not f:
        (Path(root) / path).write_text(merged)
        nm.git("add", path, root=root)
cat = Path(root) / nm.CATALOGUE
if not faults:
    fixed = nm.with_count(cat.read_text(), (Path(root) / nm.COMPONENTS).read_text())
    cat.write_text(fixed)
    nm.git("add", nm.CATALOGUE, root=root)
if faults:
    nm.git("merge", "--abort", check=False, root=root)
    sys.exit("NOT merged:\n" + "\n".join(faults))
nm.git("commit", "-q", "-m", f"Merge night branch {BRANCH} (night_merge's rules, {len(conflicted)} conflicts; {CLS}: r02 and "
       f"r03 added the same setting side, the class kept is r03's, proven: runs/NIGHT_MERGE_FIXES_RUN.md)\n\n"
       "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
       "Claude-Session: https://claude.ai/code/session_012maTgTqiiBHiGJkdBNusys", root=root)
print(f"{BRANCH}: merged ({len(conflicted)} conflicts: {', '.join(Path(c).name for c in conflicted)})")
