"""B23: rename the stored records' market-profile fields to regime fields, in one pass (operator's rule: stored records
are rewritten only by one script, with a proof; never `backtests/`). What it rewrites, and only that:
- an idea's or a brief's header line `profile: X` -> `regime: X` (the header block between the first two `---`);
- a plan's line `Profile: X (...)` -> `Regime: X (...)` (the rest of the line, what it was built with, kept);
- a run's target_box.json and common/earlier_idea_sides.json: the key "profile" -> "regime";
- the combination's boxes.csv files: the column "profile" -> "regime".
Not touched: backtests/, configs (their component ids are names only), the step 7 lines' records of a model's answer
(result.json, analysis.md: no reader reads a field there), topics/ and runs/ (reading material).
  python3 runs/b23_build/rename_records.py count|apply
"""
import csv, io, json, re, subprocess, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]


def tracked(*patterns):
    out = subprocess.run(["git", "ls-files", *patterns], cwd=STEPS, capture_output=True, text=True, check=True).stdout
    return [STEPS / l for l in out.splitlines() if "/backtests/" not in l and not l.startswith(("topics/", "runs/"))]


def header_md(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    head = text[:end]
    new = re.sub(r"^profile:", "regime:", head, flags=re.M)
    return None if new == head else new + text[end:]


def plan_md(text):
    new = re.sub(r"^Profile: ", "Regime: ", text, flags=re.M)
    return None if new == text else new


def key_json(text):
    """The key only: `"profile":` -> `"regime":` (the file's own layout kept; the value is checked to stay the same)."""
    new = text.replace('"profile":', '"regime":')
    if new == text:
        return None
    walk = lambda x: ({("regime" if k == "profile" else k): walk(v) for k, v in x.items()} if isinstance(x, dict)
                      else [walk(v) for v in x] if isinstance(x, list) else x)
    assert json.loads(new) == walk(json.loads(text))
    return new


def column_csv(text):
    first, _, rest = text.partition("\n")
    cols = next(csv.reader([first]))
    if "profile" not in cols:
        return None
    return ",".join("regime" if c == "profile" else c for c in cols) + "\n" + rest


def jobs():
    for f in tracked("*.md"):
        t = f.read_text(encoding="utf-8")
        for kind, fn in (("header line profile:", header_md), ("plan line Profile:", plan_md)):
            if kind.startswith("plan") and "/03_test_plan/" not in f.as_posix():
                continue
            new = fn(t)
            if new is not None:
                yield kind, f, new; t = new
    for f in tracked("*target_box.json", "common/earlier_idea_sides.json"):
        new = key_json(f.read_text(encoding="utf-8"))
        if new is not None:
            yield "json key profile", f, new
    for f in tracked("orchestration/combine/*boxes.csv"):
        new = column_csv(f.read_text(encoding="utf-8"))
        if new is not None:
            yield "csv column profile", f, new


def main():
    mode = sys.argv[1]
    counts, last = {}, {}
    for kind, f, new in jobs():
        counts[kind] = counts.get(kind, 0) + 1
        last[f] = new
    for k, n in counts.items():
        print(f"{k}: {n} files")
    print(f"files: {len(last)}")
    if mode == "apply":
        for f, new in last.items():
            f.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
