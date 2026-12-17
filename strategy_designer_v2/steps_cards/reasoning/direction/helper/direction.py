"""direction: the reasoning layer's last step (card: ../card.md; 2026-12-16, the operator: the how and the theme merged
into one step). Code only, no model call.

  VENV reasoning/direction/helper/direction.py --campaign C [--budget USD]

One output, two readers, one source: **the requirements** a new strategy must meet so that it reduces the need's
metric, each with its check (read by the judge), and **the same requirements in words** for the research run (read by
`run_brief`, whose step 1 writes the brief). The requirements come from the measured parts of the need's split, turned
the other way (the how's rule of 2026-12-16): the side held, then each kind of part of the decision, ordered by the loss
it carries; a property the why did not measure is "open". **Where:** the coins the why named (its "on which coins"
level); the parts are read on the first of them (the coins the why's next levels read). The words are an aggregation of
the requirements (no wording of their own). No box by default (the operator's review, point 2): the coins named,
market type included, are in the words. Reads why/C_run/chain.json, need/C_run/need.json; writes direction/C_run/
direction.json, direction.md, research.txt, command.md.

Why this cannot leak: words and checks written from finished measures; the research run tests on its own data.
"""
import argparse, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
REPO = REASONING.parents[2]
OTHER = {"long": "short", "short": "long"}
ONE = {"signals": "signal", "holding periods": "holding period", "the trade gate": "trade gate"}
VERB = {"signals": ("carry", "add"), "holding periods": ("carry", "add"), "the trade gate": ("carries", "adds")}
KIND = {"signals": ("signal", "its signal's position does not lose in the portfolio's worst falls",
                    "which property of the signal fails (the data it reads, its length, its threshold, its form): not measured"),
        "holding periods": ("hold", "it does not keep a position after its signal has faded", None),
        "the trade gate": ("gate", "its trade gate does not add loss in the portfolio's worst falls", None)}


def where(need):
    """The coins the why named, in words, and the group the parts are read on (the first named), or all coins."""
    groups = need["metric"].get("by coin group") or []
    if not groups:
        return "", None
    names = [g["coins"] for g in groups]
    return (", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]), groups[0]


def build(chain, need):
    """The requirements (the how's lines, with where) and their checks."""
    if need.get("target") is None:
        return {"requirements": [], "reason": need.get("reason")}
    m, held = need["metric"], need["held side"]
    on, first = where(need)
    on_txt = f", on {on}" if on else ""
    kinds = first["by kind"] if first else m["by kind"]
    req = [{"part": "the side held",
            "because": f"{chain[0]['claim']} (its side loses {-m['points']:.1f} points in the portfolio's worst falls"
                       + (f", {-first['points']:.1f} of them on {first['coins']}" if first else "") + ")",
            "so": f"its side earns in the portfolio's worst falls{on_txt}: a position that gains then (being out only "
                  f"avoids adding loss; a {OTHER[held]} position, or a {held} one held only on those falls' rising days)",
            "checked by": "its side's points on the days of the portfolio's worst falls: above 0"
                          + (f" (total, and on {first['coins']})" if first else "")}]
    for kind, pts in sorted(kinds.items(), key=lambda kv: kv[1]):
        col, so, open_ = KIND[kind]
        scope = f" on {first['coins']}" if first else ""
        if pts >= 0:
            req.append({"part": kind, "because": f"{kind} {VERB[kind][1]} no loss{scope} ({pts:+.1f} points)",
                        "so": "no requirement", "checked by": "none"})
            continue
        r = {"part": kind, "because": f"{kind} {VERB[kind][0]} {pts:+.1f} points of it{scope}", "so": so,
             "checked by": f"its {ONE[kind]} part's points on the days of the portfolio's worst falls: at least 0"}
        if open_:
            r["open"] = open_
        req.append(r)
    return {"requirements": req, "where": on or "all the portfolio's coins",
            "open": ["its side (a position that gains in the falls)"] + [r["open"] for r in req if r.get("open")]
                    + ["its signal itself (the research's job)"],
            "explained by": need.get("explained by", {}).get("level 2"), "need": need["sentence"]}


def words(d):
    """The requirements in words for the research run: an aggregation, nothing added."""
    if not d["requirements"]:
        return ""
    lines = [f"The portfolio's need: {d['need']}.", f"Where: {d['where']}."]
    lines += [f"Because {r['because']}, the new strategy: {r['so']}." for r in d["requirements"] if r["so"] != "no requirement"]
    lines.append("Open: " + "; ".join(d["open"]) + ".")
    return " ".join(lines)


def markdown(d, portfolio):
    if not d["requirements"]:
        return f"# Direction, {portfolio}\n\nNo direction: {d.get('reason')}.\n"
    out = [f"# Direction, {portfolio}", "", f"**The need:** {d['need']}.", "", f"**Where:** {d['where']}.", "",
           "## Requirements (read by the judge)", "",
           "| Part | Because (measured) | So the new strategy | Checked by |", "|---|---|---|---|"]
    out += [f"| {r['part']} | {r['because']} | {r['so']} | {r['checked by']} |" for r in d["requirements"]]
    out += ["", f"**Explained by (not a requirement):** {d['explained by']}.", "", "**Open:** " + "; ".join(d["open"]) + ".",
            "", "## The same, in words (read by the research run)", "", d["words"], ""]
    return "\n".join(out)


def run(campaign, budget=40):
    c = json.loads((REASONING / "why" / f"{campaign}_run" / "chain.json").read_text())
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    d = build(c["chain"], need)
    d["words"] = words(d)
    out = STEP / f"{campaign}_run"
    out.mkdir(parents=True, exist_ok=True)
    (out / "direction.json").write_text(json.dumps({"portfolio": c["info"]["portfolio"], **d}, indent=1) + "\n")
    (out / "direction.md").write_text(markdown(d, c["info"]["portfolio"]))
    (out / "research.txt").write_text(d["words"] + "\n")
    (out / "command.md").write_text("```\n" + command(campaign, (out / "research.txt").relative_to(REPO), budget) + "\n```\n")
    return d


def command(campaign, words_file, budget):
    """The research run's command: the words as its theme; no box (the operator's review, point 2); `--need` so that
    every idea of the run is judged against the campaign's need (orchestration/run_brief/card.md)."""
    return ("python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py "
            f"--run {campaign}_direction_run --theme \"$(cat {words_file})\" --need {campaign} --data-use 2 "
            f"--budget {budget} --python VENV_PYTHON")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--budget", type=float, default=40)
    a = ap.parse_args(argv)
    d = run(a.campaign, a.budget)
    print(d["words"] or d.get("reason"))
    return d


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
