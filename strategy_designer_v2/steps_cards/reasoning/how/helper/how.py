"""how: the reasoning layer's how step (card: ../card.md). Code only, no model call.

  VENV reasoning/how/helper/how.py --campaign C

What shape must a new strategy have so that, added to the portfolio, it widens the need's number? One line per
"because" of the why's chain, in its order, each speaking of the element its because names, turned the other way
(the form: Because "<claim>" -> so the new strategy "<opposite>"), each with the measure that will check it. Nothing
filtered: a part holding no share of the exposure gets its line ("no requirement"). It names no signal (no indicator,
rule or threshold), proposes a new strategy only, lists the held signals' components so the brief avoids them, and
leaves open what the chain does not decide (the signal, its information, its side). Reads why/C_run/chain.json and
need/C_run/need.json; writes how/C_run/how.json, how.md.

Why this cannot leak: it reads only the why's and the need's finished measures.
"""
import argparse, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
MOVES = {"fell hard": "falls hard", "fell": "falls", "rose": "rises", "rose hard": "rises hard", "flat": "is flat"}
OTHER = {"long": "short", "short": "long"}


def moves(bands):
    return "the market " + " or ".join(MOVES[b] for b in bands)


def held_components(elements):
    """Every held strategy's components: 'id (Class)', once each, sorted (approved rule 5: the brief avoids them)."""
    out = set()
    for el in elements.values():
        for cid, c in (el.get("components") or {}).items():
            out.add(f"{cid} ({c.get('class', '?')})")
    return sorted(out)


def explained(need):
    """The why's explanation the need keeps beside its metric (since 2026-12-16: `explained by`)."""
    return need.get("explained by", need)


def level1_line(l1, need):
    """The cause, turned the other way, for the term level 1 named (the side held, or the coins chosen)."""
    held, fall = need["held side"], moves(explained(need)["costly"])
    if l1["term"] == "side":
        return {"element": "the side held", "because": l1["claim"],
                "so": (f"does not lose from its side when {fall}: a {held} that steps aside before "
                       f"those moves, or a {OTHER[held]} that leans in before them; the side stays open"),
                "checked by": "its side's points (position x the market's move) on those days, at least 0"}
    return {"element": "the coins chosen", "because": l1["claim"],
            "so": "does not lose from the coins it chooses against the market on those days",
            "checked by": "its coins-chosen points on those days, at least 0"}


def kind_line(kind, v, components):
    """One line per part of the split the why stopped on; a part holding no share of the exposure asks nothing."""
    share = v["share of the exposure before the costly moves"]
    if share is None or share <= 0:
        return {"element": kind, "because": f"{share:.0%} of the exposure is held by {kind}" if share is not None else kind,
                "so": f"no requirement ({share:.0%} of the exposure)" if share is not None else "no requirement",
                "checked by": "none"}
    kept = v["before the costly moves"] / v["before the opposite moves"] if v["before the opposite moves"] else None
    because = f"{share:.0%} of that exposure is held by {kind}, which keep {kept:.0%} of it" if kept is not None else kind
    if kind == "signals":
        return {"element": kind, "because": because,
                "so": ("has a signal that tells those moves apart, reading information other than the held signals' ("
                       + ", ".join(components) + ")"),
                "checked by": "its signal's own gap above 0"}
    if kind == "holding periods":
        return {"element": kind, "because": because,
                "so": "leaves when its information changes, not after a fixed holding period",
                "checked by": "its holding part's gap no worse than its signal's"}
    return {"element": kind, "because": because, "so": "its trade gate keeps no exposure before those moves",
            "checked by": "its trade gate's gap at least 0"}


def build(chain, need, elements):
    """The how's lines (the form, rules 1 to 6 of the card) from the why's chain and the need."""
    if need.get("target") is None:
        return {"lines": [], "reason": need.get("reason")}
    l1, l2 = chain[0], chain[1]
    ex = explained(need)
    s = ex.get("exposure by kind") or need["split"]
    comps = held_components(elements)
    lines = [level1_line(l1, need),
             {"element": "the exposure", "because": l2["claim"],
              "so": f"holds clearly less exposure before {moves(ex['costly'])} than before {moves(ex['opposite'])}",
              "checked by": "its own gap (before the opposite moves minus before the costly moves) above 0, |t| at least 2"}]
    order = sorted(("signals", "holding periods", "the trade gate"),
                   key=lambda k: -abs(s[k]["share of the exposure before the costly moves"] or 0))
    lines += [kind_line(k, s[k], comps) for k in order]
    return {"lines": lines, "held components": comps,
            "open": ["the signal itself", "its information (other than the held signals')", "its side"],
            "check of a find": "the why chain rerun with the find added: the need's gap wider",
            "need": need["sentence"]}


def markdown(how, portfolio):
    if not how["lines"]:
        return f"# How, {portfolio}\n\nNo how: {how.get('reason')}.\n"
    out = [f"# How, {portfolio}", "", f"**The need:** {how['need']}.", "",
           "| Because (the why) | So the new strategy... | Checked by |", "|---|---|---|"]
    out += [f"| {l['because']} | {l['so']} | {l['checked by']} |" for l in how["lines"]]
    out += ["", "**Open for research:** " + ", ".join(how["open"]) + ".",
            "", "**The check of a find:** " + how["check of a find"] + "."]
    return "\n".join(out) + "\n"


def run(campaign):
    c = json.loads((REASONING / "why" / f"{campaign}_run" / "chain.json").read_text())
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    how = build(c["chain"], need, c["elements"])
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
    main()
