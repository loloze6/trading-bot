"""need: the reasoning layer's need step (card: ../card.md). Code only, no model call.

  VENV reasoning/need/helper/need.py --campaign C

What does the portfolio lack so that the cause the why found weighs less? (rule of 2026-12-16, the operator's review:
points 6 and 10.) The need is stated **in the unit and on the cases of the why's level 1**: the loss carried by the
term level 1 named (the side held, or the coins chosen), in points, on the days of the portfolio's worst falls (the
falls that set the size: the why's rule 8, `why.falls_days`, the five deepest of the explore half). Its target: that
loss smaller (an absolute reduction). Split by the parts the why stopped on (signals, holding periods, trade gate),
by strategy, by fall and by the coins the why named: every split adds up to the target. The why computes it once
(`chain.worst_falls_loss`, its level 1's "the loss in the worst falls"); the need reads it (2026-12-16: no second
computation). The why's levels 2 and 3 (exposure, the share kept) explain the loss; they are kept beside, never as the
metric. Reads why/C_run/chain.json; writes need/C_run/need.json, need.md.

Why this cannot leak: the why's frame (explore half, the sizing's coin-days, no final coin); each day's position is
the one held from the previous close.
"""
import argparse, json, sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
sys.path.insert(0, str(REASONING / "why" / "helper"))
import chain as C  # noqa: E402

KINDS = C.KINDS
MOVES = {"fell hard": "falls hard", "fell": "falls", "rose": "rises", "rose hard": "rises hard", "flat": "is flat"}


def moves(bands):
    """The bands in plain words ("the market falls hard or falls"), as the why writes them."""
    return "the market " + " or ".join(MOVES[b] for b in bands)


def falls(x):
    """The portfolio's worst falls, labelled (the why's `chain.fall_labels`; kept for the need's validation script)."""
    return C.fall_labels(x)


def build(chain, x=None):
    """The need from the why's chain (rule of 2026-12-16): its metric is the why's level-1 loss in the worst falls,
    computed once by the why (`chain.worst_falls_loss`) and read here; `x` is not used (kept for old callers)."""
    l1 = chain[0]
    term = l1.get("term")
    m = l1.get("measures", {}).get("the loss in the worst falls")
    if term not in ("side", "coins chosen") or m is None:
        return {"target": None, "reason": "the why's level 1 named no position term (" + str(l1.get("stop", term)) + ")"}
    held = "long" if chain[1]["measures"]["exposure"]["before the costly moves"] > 0 else "short"
    what = "its side" if term == "side" else "the coins it chooses"
    sentence = (f"the portfolio needs to lose less from {what} in its worst falls: today {what} loses "
                f"{-m['points']:.1f} points over the {m['days']} days of its five deepest falls (2016-2021)")
    l3 = chain[2]["measures"] if len(chain) > 2 else {}
    return {"cause": l1["claim"], "held side": held, "term": term,
            "target": {"measure": f"the points {what} loses on the days of the portfolio's five deepest falls (explore half)",
                       "today": m["points"], "smaller loss is better": True},
            "sentence": sentence, "metric": {k: v for k, v in m.items() if not k.startswith("by half")},
            "checks": {"each half, its own five deepest falls": m.get("by half, its own five deepest falls", {})},
            # the why's explanation (levels 2 and 3), kept for the direction; not the metric
            "explained by": {"level 2": chain[1]["claim"], "level 3": chain[2]["claim"] if len(chain) > 2 else None,
                             "costly": l1["measures"]["by what happened"]["costly"],
                             "opposite": l1["measures"]["by what happened"]["opposite"],
                             "exposure by kind": l3.get("exposure by kind")}}


def markdown(need, portfolio):
    if need.get("target") is None:
        return f"# Need, {portfolio}\n\nNo need: {need['reason']}.\n"
    m = need["metric"]
    out = [f"# Need, {portfolio} (explore half)", "", f"**The need:** {need['sentence']}.", "",
           f"From the why: because {need['cause']}; explained by: {need['explained by']['level 2']}; "
           f"{need['explained by']['level 3']}.", "",
           "## The need's metric, split (each split adds up)", "",
           f"| Part | Points in the worst falls |", "|---|---|",
           f"| **portfolio, {need['term']}** | **{m['points']:+.1f}** |"]
    out += [f"| {k} | {v:+.1f} |" for k, v in m["by kind"].items()]
    out += ["", "| Fall | From | To | Days | The term's points | The portfolio's points |", "|---|---|---|---|---|---|"]
    out += [f"| {f['fall']} | {f['from']} | {f['to']} | {f['days']} | {f['points']:+.1f} | {f['portfolio points']:+.1f} |"
            for f in m["by fall"]]
    if m.get("by coin group"):
        out += ["", "| Coins the why named (groups overlap) | Points in the worst falls | Share of the total | Signals | Holding periods | Trade gate |",
                "|---|---|---|---|---|---|"]
        out += [f"| {g['coins']} | {g['points']:+.1f} | {g['share of the total']:.0%} | {g['by kind']['signals']:+.1f} | "
                f"{g['by kind']['holding periods']:+.1f} | {g['by kind']['the trade gate']:+.1f} |" for g in m["by coin group"]]
    out += ["", "| Strategy | The term's points in the worst falls |", "|---|---|"]
    out += [f"| {r['strategy']} | {r['points']:+.1f} |" for r in m["by strategy"]]
    out += ["", "## Checks", "", "| Where | Points | Days |", "|---|---|---|"]
    out += [f"| {n} (its own five deepest falls) | {v['points']:+.1f} | {v['days']} |"
            for n, v in need["checks"]["each half, its own five deepest falls"].items()]
    return "\n".join(out) + "\n"


def run(campaign, portfolio=None, frame=None):
    c = json.loads((REASONING / "why" / f"{campaign}_run" / "chain.json").read_text())
    need = build(c["chain"])
    out = STEP / f"{campaign}_run"
    out.mkdir(parents=True, exist_ok=True)
    (out / "need.json").write_text(json.dumps({"portfolio": c["info"]["portfolio"], **need}, indent=1) + "\n")
    (out / "need.md").write_text(markdown(need, c["info"]["portfolio"]))
    return need


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    a = ap.parse_args(argv)
    need = run(a.campaign)
    print(need.get("sentence") or need.get("reason"))
    return need


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
