"""The diagnosis's facts alone (step 1 of the reasoning layer, code part; card: ../card.md): the diagnosis set's
comparisons run on portfolio P, written as `diagnose.py` writes them, with no model call.

  VENV reasoning/diagnosis/helper/facts.py --campaign C [--portfolio P] [--out DIR]

Writes reasoning/diagnosis/C_run/facts.json and facts.md (or in DIR, e.g. to compare a rerun with a campaign's files).
The same functions as diagnose.py's step 1 (`run_set`, `facts_md`, the set `diagnosis_set.json`): one code, so the
facts are the same whichever entry point wrote them.
"""
import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import diagnose  # noqa: E402
from lib import write_atomic  # noqa: E402  (common/lib.py, on the path through diagnose)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(diagnose.LIVE))
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    run = a.out or diagnose.STEP / f"{a.campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    comps = diagnose.run_set(json.loads(diagnose.SET.read_text()), a.portfolio)
    facts = {"portfolio": a.portfolio, "comparisons": comps}
    text = diagnose.facts_md(comps, a.portfolio)
    write_atomic(run / "facts.json", json.dumps(facts, indent=1) + "\n")
    write_atomic(run / "facts.md", text if text.endswith("\n") else text + "\n")
    failed = [c["name"] for c in comps if "error" in c]
    print(f"diagnosis set: {len(comps) - len(failed)} of {len(comps)} comparisons ran"
          + (f"; failed: {', '.join(failed)}" if failed else "") + f"; written in {run}")
    return 1 if failed else 0


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    sys.exit(main())
