"""how: the reasoning layer's how step (card: ../card.md). Code only, no model call.

  VENV reasoning/how/helper/how.py --campaign C

What shape must a new strategy have so that, added to the portfolio, it reduces the need's metric? (rule of
2026-12-16, the operator's review, point 1: "only lines turning a measured because the other way".) One line per
measured "because" that names a part of the need's split: the term level 1 named (the side held), then each kind of
part the why stopped on (signals, holding periods, trade gate), ordered by the loss it carries. Each line turns its
"because" the other way and is checked by **the need's metric on the part it names** (one metric for the whole chain).
A property the why did not measure is "open", never guessed. The why's level 2 (the exposure kept) explains level 1;
it is shown beside, not a line. Reads why/C_run/chain.json and need/C_run/need.json; writes how/C_run/how.json, how.md.

Why this cannot leak: it reads only the why's and the need's finished measures.
"""
import argparse, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
OTHER = {"long": "short", "short": "long"}
KIND_LINES = {
    "signals": ("its signal's position does not lose in the portfolio's worst falls",
                "which property of the signal (the data it reads, its length, its threshold, its form): the why did not "
                "measure it"),
    "holding periods": ("it does not keep a position after its signal has faded: its holding part does not lose in the "
                        "portfolio's worst falls", None),
    "the trade gate": ("its trade gate does not add to the loss in the portfolio's worst falls", None),
}


def kept(need, kind):
    """The share of its exposure a kind keeps before the market's falls (the why's level 3), when measured."""
    e = (need.get("explained by") or {}).get("exposure by kind") or {}
    return (e.get(kind) or {}).get("kept")


def build(chain, need):
    """The how's lines: one per measured part of the need's split (the side, then the kinds by the loss they carry)."""
    if need.get("target") is None:
        return {"lines": [], "reason": need.get("reason")}
    m, held = need["metric"], need["held side"]
    lines = [{"element": "the side held", "because": f"{chain[0]['claim']} (its side loses {-m['points']:.1f} points in the "
                                                    f"portfolio's worst falls)",
              "so": (f"its side earns in the portfolio's worst falls: a position that gains then (being out only avoids "
                     f"adding loss; a {OTHER[held]} position, or a {held} one held only on those falls' rising days)"),
              "checked by": "its side's points on the days of the portfolio's worst falls: above 0", "part": "pos"}]
    for kind, pts in sorted(m["by kind"].items(), key=lambda kv: kv[1]):
        k = kept(need, kind)
        verb = "carries" if kind == "the trade gate" else "carry"
        because = f"{kind} {verb} {pts:+.1f} points of it" + (f" (keeping {k:.0%} of their exposure before the market's falls)" if k else "")
        if pts >= 0:
            lines.append({"element": kind, "because": because, "so": "no requirement (it adds no loss)",
                          "checked by": "none", "part": None})
            continue
        so, open_ = KIND_LINES[kind]
        line = {"element": kind, "because": because, "so": so,
                "checked by": f"its {kind} part's points on the days of the portfolio's worst falls: at least 0",
                "part": {"signals": "signal", "holding periods": "hold", "the trade gate": "gate"}[kind]}
        if open_:
            line["open"] = open_
        lines.append(line)
    return {"lines": lines,
            "explained by": need.get("explained by", {}).get("level 2"),
            "open": ["its side"] + [l["open"] for l in lines if l.get("open")] + ["its signal itself (the research's job)"],
            "check of a find": "the need's metric on the find's own record, total and by part (the judge's question)",
            "need": need["sentence"]}


def markdown(how, portfolio):
    if not how["lines"]:
        return f"# How, {portfolio}\n\nNo how: {how.get('reason')}.\n"
    out = [f"# How, {portfolio}", "", f"**The need:** {how['need']}.", "",
           "| Because (the why, measured) | So the new strategy... | Checked by (the need's metric on that part) |",
           "|---|---|---|"]
    out += [f"| {l['because']} | {l['so']} | {l['checked by']} |" for l in how["lines"]]
    out += ["", f"**Explained by (not a line):** {how['explained by']}.", "",
            "**Open:** " + "; ".join(how["open"]) + ".", "", "**The check of a find:** " + how["check of a find"] + "."]
    return "\n".join(out) + "\n"


def run(campaign):
    c = json.loads((REASONING / "why" / f"{campaign}_run" / "chain.json").read_text())
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    how = build(c["chain"], need)
    out = STEP / f"{campaign}_run"
    out.mkdir(parents=True, exist_ok=True)
    (out / "how.json").write_text(json.dumps({"portfolio": c["info"]["portfolio"], **how}, indent=1) + "\n")
    (out / "how.md").write_text(markdown(how, c["info"]["portfolio"]))
    return how


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    a = ap.parse_args(argv)
    how = run(a.campaign)
    for l in how["lines"]:
        print(f"Because {l['because']} -> so the new strategy {l['so']}")
    return how


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
