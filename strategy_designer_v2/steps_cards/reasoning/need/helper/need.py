"""need: the reasoning layer's need step (card: ../card.md). Code only, no model call.

  VENV reasoning/need/helper/need.py --campaign C [--portfolio P | --frame FRAME.pkl]

What does the portfolio lack so that the cause the why found weighs less? (rule of 2026-12-16, the operator's review:
points 6 and 10.) The need is stated **in the unit and on the cases of the why's level 1**: the loss carried by the
term level 1 named (the side held, or the coins chosen), in points, on the days of the portfolio's worst falls (the
falls that set the size: the why's rule 8, `why.falls_days`, the five deepest of the explore half). Its target: that
loss smaller (an absolute reduction). Split by the parts the why stopped on (signals, holding periods, trade gate),
by strategy and by fall: every split adds up to the target. The why's levels 2 and 3 (exposure, the share kept) explain
the loss; they are kept beside, for the how, never as the metric. Reads why/C_run/chain.json and the why's frame;
writes need/C_run/need.json, need.md.

Why this cannot leak: the why's frame (explore half, the sizing's coin-days, no final coin); each day's position is
the one held from the previous close.
"""
import argparse, json, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
sys.path.insert(0, str(REASONING / "why" / "helper"))
import decisions as D  # noqa: E402
import chain as C  # noqa: E402
import why as W  # noqa: E402
import coin_traits as K  # noqa: E402

KINDS = {"signals": "signal", "holding periods": "hold", "the trade gate": "gate"}
MOVES = {"fell hard": "falls hard", "fell": "falls", "rose": "rises", "rose hard": "rises hard", "flat": "is flat"}


def moves(bands):
    """The bands in plain words ("the market falls hard or falls"), as the why writes them."""
    return "the market " + " or ".join(MOVES[b] for b in bands)


def term_points(d, col="pos", term="side"):
    """The level-1 term carried by a column of the position (`pos`, or one part: signal, hold, gate), in points:
    the side held = position x the market's move; the coins chosen = position x the coin's move against the market."""
    move = d.market if term == "side" else d.move - d.market
    return 100 * float((d.scale * d[col] * move).sum())


def falls(x):
    """The worst falls (why.falls_days's falls, labelled): {day: 'fall k'}."""
    import compare
    return compare.falls_of(x.groupby("day").value.sum().sort_index())


def measure(x, term="side", lab=None):
    """The need's metric on a frame: the term's points on the days of the worst falls, split by kind of part, by
    strategy and by fall (each split adds up to the total). `lab`: the worst falls' days (default: the frame's own;
    a subset of coins is read on the whole portfolio's falls)."""
    lab = falls(x) if lab is None else lab
    d = x[x.day.isin(list(lab))].assign(fall=lambda t: t.day.map(lab))
    total = term_points(d, "pos", term)
    by_kind = {k: round(term_points(d, c, term), 1) for k, c in KINDS.items()}
    by_strategy = sorted(({"strategy": s, "points": round(term_points(g, "pos", term), 1)} for s, g in d.groupby("short")),
                          key=lambda r: r["points"])
    by_fall = []
    for f, g in sorted(d.groupby("fall"), key=lambda kv: int(kv[0].split()[1])):
        by_fall.append({"fall": f, "from": str(g.day.min().date()), "to": str(g.day.max().date()), "days": int(g.day.nunique()),
                        "points": round(term_points(g, "pos", term), 1), "portfolio points": round(100 * float(g.value.sum()), 1)})
    return {"points": round(total, 1), "days": int(d.day.nunique()), "by kind": by_kind, "by strategy": by_strategy,
            "by fall": by_fall}


def build(chain, x):
    """The need from the why's chain and its frame (rule of 2026-12-16)."""
    l1 = chain[0]
    term = l1.get("term")
    if term not in ("side", "coins chosen"):
        return {"target": None, "reason": "the why's level 1 named no position term (" + str(l1.get("stop", term)) + ")"}
    m = measure(x, "side" if term == "side" else "relative")
    held = "long" if chain[1]["measures"]["exposure"]["before the costly moves"] > 0 else "short"
    what = "its side" if term == "side" else "the coins it chooses"
    sentence = (f"the portfolio needs to lose less from {what} in its worst falls: today {what} loses "
                f"{-m['points']:.1f} points over the {m['days']} days of its five deepest falls (2016-2021)")
    halves = {}
    for n, a, b in C.HALVES:
        part = x[(x.day >= a) & (x.day <= b)]
        halves[n] = measure(part, "side" if term == "side" else "relative")
    l3 = chain[2]["measures"] if len(chain) > 2 else {}
    # by coin group (2026-12-16): the coins the why named (its "on which coins" level), read on the portfolio's falls
    named = (l1["measures"].get("on which coins") or {}).get("named (holds in the falls and each half)") or []
    by_group = []
    if named:
        xg = x if "cg:follow" in x else K.with_groups(x if "follow" in x else K.with_traits(x))
        lab = falls(x)
        for f in named:
            g = measure(xg[K.in_group(xg, f)], "side" if term == "side" else "relative", lab)
            by_group.append({"coins": K.phrase(f), "characteristic": f["characteristic"], "group": f["group"],
                             "column": f["column"], "points": g["points"], "share of the total": round(g["points"] / m["points"], 2) if m["points"] else None,
                             "by kind": g["by kind"]})
    m["by coin group"] = by_group
    return {"cause": l1["claim"], "held side": held, "term": term,
            "target": {"measure": f"the points {what} loses on the days of the portfolio's five deepest falls (explore half)",
                       "today": m["points"], "smaller loss is better": True},
            "sentence": sentence, "metric": m,
            "checks": {"each half, its own five deepest falls": {n: {"points": v["points"], "days": v["days"]} for n, v in halves.items()}},
            # the why's explanation (levels 2 and 3), kept for the how; not the metric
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
    x = pd.read_pickle(frame) if frame else D.frame(portfolio or c["info"]["portfolio"])[0]
    need = build(c["chain"], x)
    out = STEP / f"{campaign}_run"
    out.mkdir(parents=True, exist_ok=True)
    (out / "need.json").write_text(json.dumps({"portfolio": c["info"]["portfolio"], **need}, indent=1) + "\n")
    (out / "need.md").write_text(markdown(need, c["info"]["portfolio"]))
    return need


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio")
    ap.add_argument("--frame", help="the why's frame already read (a pickle of decisions.frame)")
    a = ap.parse_args(argv)
    need = run(a.campaign, a.portfolio, a.frame)
    print(need.get("sentence") or need.get("reason"))
    return need


if __name__ == "__main__":
    main()
