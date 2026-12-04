"""One-off proof (runs/MERGE_MECHANICS_BUILD_RUN.md): each given merge replayed twice from its first parent, with
night_merge before this build (`7f105b2602e`) and with it now; the two results compared file by file (git trees).
Where no rule 8 case exists, the build must change nothing.

  VENV_PYTHON runs/merge_mechanics_build/old_vs_new.py MERGE_COMMIT [MERGE_COMMIT ...]     (from the repository root)
"""
import importlib.util, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
HELPER = "strategy_designer_v2/steps_cards/orchestration/night_merge/helper/night_merge.py"


def git(*a, cwd=ROOT):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True).stdout.strip()


def module(name, source):
    d = Path(tempfile.mkdtemp())
    (d / f"{name}.py").write_text(source)
    spec = importlib.util.spec_from_file_location(name, d / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


old = module("night_merge_old", git("show", f"7f105b2602e:{HELPER}"))
new = module("night_merge_new", (ROOT / HELPER).read_text())
new.DATA = ROOT / "trading-bot" / "local_data"
for merge in sys.argv[1:]:
    first, second = git("log", "-1", "--format=%p", merge).split()
    trees = {}
    for name, nm in (("before the build", old), ("now", new)):
        with tempfile.TemporaryDirectory() as d:
            wt = Path(d) / "wt"
            subprocess.run(["git", "worktree", "add", "-q", "--detach", str(wt), first], cwd=ROOT, check=True)
            try:
                git("config", "user.email", "t@t", cwd=wt); git("config", "user.name", "t", cwd=wt)
                faults, conflicted = nm.merge_branch(second, str(wt))
                trees[name] = (git("rev-parse", "HEAD^{tree}", cwd=wt) if not faults else None, len(conflicted), faults)
            finally:
                subprocess.run(["git", "worktree", "remove", "--force", str(wt)], cwd=ROOT)
    (a, na, fa), (b, nb, fb) = trees["before the build"], trees["now"]
    diff = git("diff", "--name-only", a, b).splitlines() if a and b else ["(a replay stopped)"]
    print(f"{merge} ({git('log', '-1', '--format=%s', merge)[:80]}): before the build {na} conflicts"
          f"{', stopped' if fa else ''}; now {nb}{', stopped' if fb else ''}; files differing: {len(diff)}"
          + "".join(f"\n    {p}" for p in diff), flush=True)
