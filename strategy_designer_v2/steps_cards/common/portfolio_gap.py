"""The portfolio's gap (common/portfolio_gap.md): where its falls come from, by market state, in points of return.

Pure: it reads the results of two comparisons of the diagnosis set (reasoning/diagnosis/helper/diagnosis_set.json),
`falls_by_box` (the portfolio's points by fall and box) and `loss_days_by_box` (its points by day of loss or gain and
box), as the comparison tool writes them. Used by the diagnosis (the facts' gap table) and the reasoning cycle (a
research direction's gap size).

Why this cannot leak: it is a reading of finished records after the fact, for the reasoning layer; nothing here is read
by a strategy (the box is the coin's regime at the previous close, the comparison tool's rule).
"""
FALLS_FACT = "falls_by_box"
LOSS_DAYS_FACT = "loss_days_by_box"
OUTSIDE = "outside"


def state_of(box):
    """The market state of a box ("falling agitated, long" -> "falling agitated"); None for no box."""
    if not box or not isinstance(box, str):
        return None
    s = box.split(",")[0].strip().lower()
    return s or None


def side_of(box):
    parts = [p.strip().lower() for p in str(box or "").split(",")]
    return parts[1] if len(parts) > 1 else None


def _rows(result):
    if not isinstance(result, dict):
        return []
    tables = result.get("tables") or {}
    t = tables.get("all") or next(iter(tables.values()), {})
    return t.get("rows") or []


def by_state(falls_result, loss_days_result=None):
    """One row per market state, the largest loss first: the portfolio's points over its deepest falls (all of them
    added; each fall one case), its loss there (the points' opposite when negative, else 0), in how many of the falls
    it lost points there, the points by side held, and its points on its days of loss (all years)."""
    states, falls = {}, set()
    for r in _rows(falls_result):
        f, box, pts = r.get("fall"), r.get("box"), r.get("measure")
        if f in (None, OUTSIDE) or box is None or pts is None:
            continue
        falls.add(f)
        st = states.setdefault(state_of(box), {"points": 0.0, "by_fall": {}, "by_side": {}})
        st["points"] += pts
        st["by_fall"][f] = st["by_fall"].get(f, 0.0) + pts
        st["by_side"][side_of(box)] = st["by_side"].get(side_of(box), 0.0) + pts
    loss_days = {}
    for r in _rows(loss_days_result):
        if r.get("portfolio_day") == "loss day" and r.get("box") and r.get("measure") is not None:
            loss_days[state_of(r["box"])] = loss_days.get(state_of(r["box"]), 0.0) + r["measure"]
    out = []
    for name, st in states.items():
        out.append({"state": name, "loss_points": round(max(0.0, -st["points"]), 2), "points": round(st["points"], 2),
                    "falls_lost": sum(v < 0 for v in st["by_fall"].values()), "falls": len(falls),
                    "by_side": {k: round(v, 2) for k, v in sorted(st["by_side"].items())},
                    "loss_day_points": round(loss_days[name], 2) if name in loss_days else None})
    return sorted(out, key=lambda r: (-r["loss_points"], r["state"] or ""))


def facts_results(facts):
    """The two results from a diagnosis's facts (facts.json: {"comparisons": [{name, result}]}), None when absent."""
    comps = {c.get("name"): c.get("result") for c in (facts or {}).get("comparisons", []) if isinstance(c, dict)}
    return comps.get(FALLS_FACT), comps.get(LOSS_DAYS_FACT)


def offset_loss(row, side):
    """The loss a strategy on `side` in this state could offset: the points of the sides held other than its own
    (a strategy on the side that carries the loss falls with it), their opposite when negative, else 0; with no side
    named, every side's."""
    pts = sum(v for k, v in row["by_side"].items() if side is None or k != side)
    return round(max(0.0, -pts), 2)


def gap_points(facts, target_box):
    """A research direction's gap size (common/portfolio_gap.md): the portfolio's loss in points over its deepest falls
    in the market state the direction's box names, carried by the sides other than the box's side (0.0 when none);
    None when the direction names no box or the facts hold no falls_by_box result."""
    state = state_of(target_box)
    falls, days = facts_results(facts)
    if state is None or falls is None:
        return None
    row = next((r for r in by_state(falls, days) if r["state"] == state), None)
    return offset_loss(row, side_of(target_box)) if row else 0.0


def gap_line(facts, target_box):
    """One plain sentence on the gap a direction targets, for its file and its theme; None when unmeasured."""
    state = state_of(target_box)
    falls, days = facts_results(facts)
    if state is None or falls is None:
        return None
    row = next((r for r in by_state(falls, days) if r["state"] == state), None)
    if row is None:
        return f"The portfolio held nothing in {state} markets during its deepest falls."
    sides = ", ".join(f"{k} {v:+.2f}" for k, v in row["by_side"].items())
    side = side_of(target_box)
    return (f"Over its {row['falls']} deepest falls the portfolio lost {row['loss_points']:.2f} points of return in "
            f"{state} markets (lost in {row['falls_lost']} of {row['falls']} falls; points by the side it held: {sides}); "
            + (f"a {side} strategy there could offset {offset_loss(row, side):.2f} of them (the sides other than its own)."
               if side else f"{offset_loss(row, None):.2f} points to offset."))


def table_md(falls_result, loss_days_result=None):
    """The gap by market state as a Markdown table (the diagnosis's facts)."""
    rows = by_state(falls_result, loss_days_result)
    out = ["| market state | loss over the deepest falls (points) | falls lost in | points by side held | points on days of loss |",
           "|---|---|---|---|---|"]
    for r in rows:
        sides = ", ".join(f"{k} {v:+.2f}" for k, v in r["by_side"].items())
        out.append(f"| {r['state']} | {r['loss_points']:.2f} | {r['falls_lost']} of {r['falls']} | {sides} | "
                   f"{'' if r['loss_day_points'] is None else format(r['loss_day_points'], '.2f')} |")
    return out
