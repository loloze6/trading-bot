"""Proof (d) of E34 (record: runs/C1221_BUILDER_RULE_RUN.md): real past builds re-applied with the new class rule give
the components file as it was recorded.

For each build record `components/builds/<Class>/answer.md` (its last "```python class" block: the source the build
kept): the commit at which the components file first holds exactly that class (git log -S on the class line, oldest
first; the record and the code were sometimes committed apart). The file at that commit's parent, with the class written
by build_component.with_class (the new rule), is compared with the file at that commit. Where the commit changed the
file elsewhere too (another class, a merge), the comparison is the class's lines and every other line of the parent.

  VENV_PYTHON -I .../reapply_builds.py   -> reapply_builds.json
Why this cannot leak: it reads git history and rewrites text; no data, no decision.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
sys.path.insert(0, str(STEPS / "components" / "helper"))
import build_component as B  # noqa: E402

FILE = "trading-bot/strategies/strategy_components.py"


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True).stdout


out = {"builds": 0, "same_file": 0, "same_class_other_changes_in_the_commit": 0, "differ": [], "no_record": 0}
for answer in sorted((STEPS / "components" / "builds").glob("*/answer.md")):
    name = answer.parent.name
    text = answer.read_text(encoding="utf-8")
    blocks = re.findall(r"```python class\n(.*?)```", text, re.S)
    if not blocks:
        out["no_record"] += 1
        continue
    want = blocks[-1].rstrip() + "\n"
    c = parent = after = None
    for h in reversed(git("log", "--format=%H", f"-Sclass {name}(", "--", FILE).split()):   # every commit touching the line
        for h2 in [h] + git("log", "--format=%H", f"{h}..HEAD", "--", FILE).split()[::-1]:
            a2 = git("show", f"{h2}:{FILE}")
            if B.class_source(a2, name) == want:
                c, after, parent = h2, a2, git("show", f"{h2}^:{FILE}")
                break
        if c:
            break
    if not c:
        out["no_record"] += 1
        continue
    out["builds"] += 1
    rebuilt = B.with_class(parent, name, blocks[-1])
    if rebuilt == after:
        out["same_file"] += 1
        continue
    # the commit changed the file elsewhere too: compare the class, and that the parent's other lines are kept
    same_class = B.class_source(rebuilt, name) == B.class_source(after, name)
    kept = rebuilt.replace(B.class_source(rebuilt, name), "") == parent.replace(B.class_source(parent, name) or "", "") \
        if B.class_source(parent, name) else rebuilt.startswith(parent.rstrip())
    if same_class and kept:
        out["same_class_other_changes_in_the_commit"] += 1
    else:
        out["differ"].append({"class": name, "commit": c[:11], "same_class": same_class, "rest_kept": kept})
(HERE / "reapply_builds.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: (v if k != "differ" else len(v)) for k, v in out.items()}))
for d in out["differ"][:10]:
    print(d)
