"""in_run: the judge inside a research run (the operator, 2026-12-16: "launch the judge on every run of the research
workflow independently from step 5 or 6 results"; card: ../card.md, section 6).

A run serves a need when it was started with `run_brief --need CAMPAIGN` (the reasoning campaign whose need and
direction the run's theme came from): `orchestration/loop/<run>/need.json`. Then every idea the run backtests is
judged right after its backtest, whatever steps 5 and 6 say (`orchestration/run_idea/<run>/judge/<rid>.json`), and two
readers use the answer: line 7.d (a repair of an idea that reduces the cause keeps the reduction) and select_next
(follow-ups of an idea that reduces the cause come first). A run without a need: nothing is judged (no need's metric
to judge against), every idea's row says so, and nothing else changes.
"""
import json
from pathlib import Path

STEPS = Path(__file__).resolve().parents[3]
READERS = ("07d_not_profitable",)          # the step 7 lines that read the answer (the operator, 2026-12-16)


def need_file(run, root=STEPS):
    return root / "orchestration" / "loop" / run / "need.json"


def run_need(run, root=STEPS):
    """The reasoning campaign whose need the run serves, or None."""
    try:
        return json.loads(need_file(run, root).read_text()).get("campaign")
    except (OSError, ValueError, AttributeError):
        return None


def start(run, campaign, root=STEPS):
    """Record the need a run serves (once; a resumed run keeps it, another campaign is refused)."""
    if campaign is None:
        return run_need(run, root)
    need = root / "reasoning" / "need" / f"{campaign}_run" / "need.json"
    if not need.exists():
        raise SystemExit(f"no need for the campaign {campaign}: {need}")
    have = run_need(run, root)
    if have and have != campaign:
        raise SystemExit(f"{run} already serves the need of {have}; it cannot serve {campaign}")
    f = need_file(run, root)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"campaign": campaign, "need": json.loads(need.read_text()).get("sentence")}, indent=1) + "\n")
    return campaign


def judge_file(run, rid, root=STEPS):
    return root / "orchestration" / "run_idea" / run / "judge" / f"{rid}.json"


def answer(run, rid, root=STEPS):
    try:
        return json.loads(judge_file(run, rid, root).read_text())
    except (OSError, ValueError):
        return None


def label(a):
    """The judge's answer in the run's table."""
    if a is None:
        return "not judged"
    w, o = a["in the window"], a["outside the window"]
    out = "" if a["confirmed outside"] is None else (", confirmed outside" if a["confirmed outside"] else ", not confirmed outside")
    return (f"{'reduces' if a['reduces the cause'] else 'does not reduce'} the cause ({w['points']:+.2f} in the window"
            f", {o['points']:+.2f} outside{out})")


def reduces(run, idea, root=STEPS):
    """Whether the run's judge says an idea (its id, or its backtest's id) reduces the cause; None when not judged."""
    d = root / "orchestration" / "run_idea" / run / "judge"
    for f in sorted(d.glob(f"{idea}*.json")) if d.exists() else []:
        if f.stem == idea or f.stem.startswith(idea + "_"):
            a = json.loads(f.read_text())
            return bool(a.get("reduces the cause"))
    return None


def note(run, rid, line_name, root=STEPS):
    """What a reading line is told (7.d): the judge's answer and what follows for a repair; empty otherwise."""
    if line_name not in READERS or not run_need(run, root):
        return ""
    a = answer(run, rid, root)
    if not a or not a.get("reduces the cause"):
        return ""
    return ("\n[THE REASONING LAYER'S JUDGE ON THIS IDEA]\nThis run serves a need of the portfolio: "
            + json.loads(need_file(run, root).read_text()).get("need", "") + ". The judge says this idea reduces it: "
            + label(a) + ". A repair must keep that reduction: the same behaviour in the portfolio's worst falls, at a "
            "lower cost the rest of the time; a repair that makes it pay alone by giving up that behaviour does not "
            "serve the run.\n")
