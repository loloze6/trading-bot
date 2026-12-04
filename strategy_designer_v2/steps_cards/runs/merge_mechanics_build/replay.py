"""One-off proof (runs/MERGE_MECHANICS_BUILD_RUN.md): the night's real merges replayed with night_merge as it is now
(rule 8 included), each from its own first parent, the branch its second parent; the replay's tree compared with the
merge commit's, file by file. The two rule 8 cases are compared on their class, spec and catalogue row (the test
`test_rule8_replays_the_two_real_cases_to_the_class_the_hand_resolution_kept`), and here on every file.

  VENV_PYTHON runs/merge_mechanics_build/replay.py MERGE_COMMIT [MERGE_COMMIT ...]     (from the repository root)
"""
import subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
sys.path.insert(0, str(ROOT / "strategy_designer_v2/steps_cards/orchestration/night_merge/helper"))
import night_merge as nm  # noqa: E402

nm.DATA = ROOT / "trading-bot" / "local_data"


def git(*a, cwd=ROOT):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True).stdout.strip()


for merge in sys.argv[1:]:
    first, second = git("log", "-1", "--format=%p", merge).split()
    with tempfile.TemporaryDirectory() as d:
        wt = Path(d) / "wt"
        subprocess.run(["git", "worktree", "add", "-q", "--detach", str(wt), first], cwd=ROOT, check=True)
        try:
            git("config", "user.email", "t@t", cwd=wt); git("config", "user.name", "t", cwd=wt)
            t = time.time()
            faults, conflicted = nm.merge_branch(second, str(wt))
            took = round(time.time() - t)
            if faults:
                print(f"{merge} ({git('log', '-1', '--format=%s', merge)[:90]}): STOPPED in {took} s: {faults}")
                continue
            diff = git("diff", "--name-only", merge, "HEAD", cwd=wt).splitlines()
            print(f"{merge} ({git('log', '-1', '--format=%s', merge)[:90]}): {len(conflicted)} conflicts by rule, "
                  f"{took} s; files differing from the merge commit: {len(diff)}"
                  + "".join(f"\n    {p}" for p in diff), flush=True)
        finally:
            subprocess.run(["git", "worktree", "remove", "--force", str(wt)], cwd=ROOT)
