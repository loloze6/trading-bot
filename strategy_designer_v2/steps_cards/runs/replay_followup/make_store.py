"""REPLAY_FOLLOWUP part 1: the replay's paying ideas put in the standard store, one run per source run
(`replay_<source run>`: brief numbers, and so families, are per run), their kept records unchanged but for run.md's
plan link (it points to the plan's new place).
  python3 make_store.py PACKS_DIR [PAY_LIST]
PACKS_DIR holds the packs `<run>__<id>.tar.gz` of the data branches regime-replay-s1..s16. PAY_LIST: the keys
`<run>__<id>` (default: every replay result whose step 6 is profitable enough).
Writes 03_test_plan/replay_<run>/plans/<id>.md and _config.json (byte for byte the pack's), and
04_backtest/replay_<run>/backtests/<id>/ (the pack's record). Nothing else; an existing record is left as it is.
Why this cannot leak: files are copied, nothing is computed."""
import json, re, shutil, sys, tarfile, tempfile
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
REPLAY = STEPS / "topics/57_review/regime_retest/replay"


def paying():
    return sorted(f.stem for f in REPLAY.glob("*.json") if json.loads(f.read_text())["after"]["step6"] == "profitable enough")


def store_run(run):
    return f"replay_{run}"


def main():
    packs = Path(sys.argv[1])
    keys = Path(sys.argv[2]).read_text().split() if len(sys.argv) > 2 else paying()
    for key in keys:
        run, rid = key.split("__", 1)
        new = store_run(run)
        plans = STEPS / "03_test_plan" / new / "plans"
        rec = STEPS / "04_backtest" / new / "backtests" / rid
        if (rec / "run.md").exists():
            continue
        with tempfile.TemporaryDirectory() as tmp, tarfile.open(packs / f"{key}.tar.gz") as tar:
            tar.extractall(tmp, filter="data")
            src = Path(tmp) / run
            plans.mkdir(parents=True, exist_ok=True)
            for f in (f"{rid}.md", f"{rid}_config.json"):
                shutil.copy2(src / "plans" / f, plans / f)
            rec.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src / rid, rec)
        md = rec / "run.md"
        link = f"- Plan: `../../../../03_test_plan/{new}/plans/{rid}.md`"
        md.write_text(re.sub(r"^- Plan: `[^`]*`", lambda m: link, md.read_text(), count=1, flags=re.M))
        print(f"{new}/{rid}")


if __name__ == "__main__":
    main()
