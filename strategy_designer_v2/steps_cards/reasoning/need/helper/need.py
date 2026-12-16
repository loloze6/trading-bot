"""need: the reasoning layer's need step (card: ../card.md). Code only, no model call.

  VENV reasoning/need/helper/need.py --campaign C

What does the portfolio lack so that the cause the why found weighs less? One number, the opposite of the why's last
finding about the whole portfolio (the gap: exposure before the opposite moves minus before the costly moves, with
its t, the why's "tells apart" test), split by the parts the why stopped on (signals, holding periods, trade gate:
the split adds up), on the same days; checked as the why checks (each half, the falls that set the size). Reads
why/C_run/chain.json; writes need/C_run/need.json, need.md.

Why this cannot leak: it reads only the why's finished measures (explore half, no final coin).
"""
import argparse, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
KINDS = ("signals", "holding periods", "the trade gate")
MOVES = {"fell hard": "falls hard", "fell": "falls", "rose": "rises", "rose hard": "rises hard", "flat": "is flat"}


def moves(bands):
    """The bands in plain words ("the market falls hard or falls"), as the why writes them."""
    return "the market " + " or ".join(MOVES[b] for b in bands)


def gap(e):
    """The gap of one exposure row: before the opposite moves minus before the costly moves (its sign says which
    way the need goes: positive = less exposure before the costly moves, what the need asks for)."""
    return round(e["before the opposite moves"] - e["before the costly moves"], 4)


def split(ek):
    """The gap of the whole and of each part, each part's share of the gap and of the exposure before the costly
    moves. The parts add up to the whole (the why's split by kind)."""
    total = gap(ek["total"])
    out = {"total": {"gap": total, "t": ek["total"]["t"], "before the costly moves": ek["total"]["before the costly moves"],
                     "before the opposite moves": ek["total"]["before the opposite moves"]}}
    for k in KINDS:
        e = ek[k]
        g = gap(e)
        out[k] = {"gap": g, "share of the gap": round(g / total, 2) if abs(total) > 1e-12 else None,
                  "before the costly moves": e["before the costly moves"],
                  "before the opposite moves": e["before the opposite moves"],
                  "share of the exposure before the costly moves": e.get("share of the exposure before the costly moves"),
                  "t": e["t"]}
    return out


def build(chain):
    """The need from the why's chain: its target (level 2, the last level about the whole portfolio) and its split
    (the level the chain stopped on), with the same checks as the why (each half, the falls that set the size)."""
    if len(chain) < 3 or "exposure by kind" not in chain[2]["measures"]:
        return {"target": None, "reason": "the why did not reach the exposure split (" + chain[-1].get("stop", "") + ")"}
    l1, l3 = chain[0], chain[2]
    costly = l1["measures"]["by what happened"]["costly"]
    opposite = l1["measures"]["by what happened"]["opposite"]
    s = split(l3["measures"]["exposure by kind"])
    tot = s["total"]
    held = "long" if tot["before the costly moves"] > 0 else "short"
    sentence = (f"the portfolio needs {held} exposure more clearly lower before {moves(costly)} than before "
                f"{moves(opposite)}: today the gap is {tot['gap']:.3f} (t {tot['t']})")
    return {"cause": l1["claim"], "level 2": chain[1]["claim"], "stopped on": l3["claim"],
            "costly": costly, "opposite": opposite, "held side": held,
            "target": {"measure": "gap: exposure before the opposite moves minus before the costly moves, with its t",
                       "today": tot["gap"], "t": tot["t"], "wider is better": True},
            "sentence": sentence, "split": s,
            "checks": {"by half": {n: split(v) for n, v in l3["measures"]["by half"].items()},
                       "in the falls that set the size": split(l3["measures"]["in the falls that set the size"])}}


def markdown(need, portfolio):
    if need.get("target") is None:
        return f"# Need, {portfolio}\n\nNo need: {need['reason']}.\n"
    s = need["split"]
    lines = [f"# Need, {portfolio} (explore half)", "",
             f"**The need:** {need['sentence']}.", "",
             f"From the why: because {need['cause']}; because {need['level 2']}; because {need['stopped on']}.", "",
             "## The need's number, split by the parts the why stopped on", "",
             "| | Exposure before the costly moves | Before the opposite moves | Gap | Share of the gap | Share of the exposure before the costly moves | t |",
             "|---|---|---|---|---|---|---|",
             f"| **portfolio** | {s['total']['before the costly moves']:.4f} | {s['total']['before the opposite moves']:.4f} | **{s['total']['gap']:+.4f}** | 100% | 100% | {s['total']['t']} |"]
    for k in KINDS:
        v = s[k]
        sg = "" if v["share of the gap"] is None else f"{v['share of the gap']:.0%}"
        se = "" if v["share of the exposure before the costly moves"] is None else f"{v['share of the exposure before the costly moves']:.0%}"
        lines.append(f"| {k} | {v['before the costly moves']:.4f} | {v['before the opposite moves']:.4f} | {v['gap']:+.4f} | {sg} | {se} | {v['t']} |")
    lines += ["", "## Checks (as the why: each half, the falls that set the size)", "",
              "| Where | Gap | t | Signals' gap | Holding periods' gap |", "|---|---|---|---|---|"]
    for n, v in list(need["checks"]["by half"].items()) + [("the falls that set the size", need["checks"]["in the falls that set the size"])]:
        lines.append(f"| {n} | {v['total']['gap']:+.4f} | {v['total']['t']} | {v['signals']['gap']:+.4f} | {v['holding periods']['gap']:+.4f} |")
    return "\n".join(lines) + "\n"


def run(campaign):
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
    main()
