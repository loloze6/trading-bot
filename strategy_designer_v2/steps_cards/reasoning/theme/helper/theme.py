"""theme: the reasoning layer's theme step (card: ../card.md; designed 2026-12-16, provisional until the operator's
review). Code only, no model call.

  VENV reasoning/theme/helper/theme.py --campaign C

The words run_brief is given, one theme per box: the situation (the box's regime and side), what the new strategy
must do (each how line, the box's side applied to the first), what it must not read (the held signals' components),
what stays open (the signal, its information). It names no indicator, rule or threshold (the how's rule 3). Reads
how/C_run/how.json, box/C_run/box.json, need/C_run/need.json; writes theme/C_run/<box>.theme.txt and commands.md.

Why this cannot leak: words written from finished measures; the research run tests on its own data.
"""
import argparse, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
SHAPE = {"long": "a long strategy that steps aside before the market's falls (long before its rises, out before its falls)",
         "short": "a short strategy that leans in before the market's falls (short before its falls, out before its rises)"}


def slug(box):
    return re.sub(r"[^a-z]+", "-", box.lower()).strip("-")


def text(box, how, need, row):
    """One theme: plain words, no signal named."""
    regime, side = [s.strip() for s in box.split(",")]
    lines = {l["element"]: l for l in how["lines"]}
    parts = [f"In {regime} markets, the portfolio stays {need['held side']} when the whole market falls: in {regime}, "
             f"its side lost {-row['side points in the costly moves']:.0f} points on the days the market fell (2016-2021), "
             f"and it held {row['exposure before the costly moves']:.3f} of exposure before those falls against "
             f"{row['exposure before the opposite moves']:.3f} before the market's rises: its strategies barely see the falls coming.",
             f"The research looks for {SHAPE[side]}, in {regime} markets: its exposure clearly lower before the market's "
             f"falls than before its rises."]
    if "signals" in lines and lines["signals"]["checked by"] != "none" and how.get("held components"):
        parts.append("Its signal must tell the market's coming falls apart from its coming rises, reading information "
                     "other than what the portfolio's strategies already read through their components ("
                     + ", ".join(sorted({c.split(" (")[1].rstrip(")") for c in how["held components"]})) + ").")
    if "holding periods" in lines and lines["holding periods"]["checked by"] != "none":
        parts.append("It leaves when its information changes, not after a fixed holding period.")
    parts.append("What it reads and its exact signal are for the research to find. This is proven wrong if, in "
                 f"{regime} markets, no information read before the close tells the market's next-day falls from its rises.")
    return " ".join(parts)


def run(campaign, budget=30, data_use=2):
    how = json.loads((REASONING / "how" / f"{campaign}_run" / "how.json").read_text())
    box = json.loads((REASONING / "box" / f"{campaign}_run" / "box.json").read_text())
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    row = next(r for r in box["by regime"] if r["regime"] == box["regime"])
    out = STEP / f"{campaign}_run"
    out.mkdir(parents=True, exist_ok=True)
    cmds = [f"# Themes and commands, campaign {campaign}", ""]
    for b in box["boxes"]:
        t = text(b, how, need, row)
        f = out / f"{slug(b)}.theme.txt"
        f.write_text(t + "\n")
        run_name = f"{campaign}_{slug(b).replace('-', '')}_run"
        cmds += [f"## {b}", "", t, "", "```",
                 f'python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run {run_name} '
                 f'--theme "$(cat {f.relative_to(REASONING.parents[2])})" --target-box "{b}" --data-use {data_use} '
                 f'--budget {budget} --python VENV_PYTHON', "```", ""]
    (out / "commands.md").write_text("\n".join(cmds))
    return box["boxes"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--budget", type=float, default=30)
    a = ap.parse_args(argv)
    print(run(a.campaign, a.budget))


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
