"""Room (the reasoning layer's step 3; card: ../card.md; the rules: common/hypothesis.md, "The one check before
research: is there room?"). Code only, no model call.

  VENV reasoning/room/helper/room.py --campaign C [--portfolio P]
  VENV reasoning/room/helper/room.py --campaign C --check "falling agitated, long" "rise without cost"

1. The place (once per campaign, room/C_run/place.json): what the portfolio itself does in each box, on its records,
   in the judge's frame: its 5 deepest falls and the rest of the time, read with the comparison tool's own functions
   (reasoning/comparison/helper/compare.py: `load`, `falls_of`, `label` for the `fall` and `box` splits; no second copy
   of a rule). Per box: the portfolio's coin-days in the falls and the rest of the time (and their shares), its points
   in each fall and the rest of the time, each held strategy's points there.
2. The verdict of every open hypothesis of the campaign (reasoning/hypotheses/C_run/H*.json) with no verdict yet, by
   its position's rule; kept with its numbers, rejected ones included (room/C_run/H<nnn>.json).
With --check BOX POSITION, the verdict of one (box, position) is printed and written as room/C_run/check_<slug>.json.

Why this cannot leak: a reading of finished records after the fact; the box is the coin's regime at the previous close
and the side held then; nothing here is read by a strategy.
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
ROOT = STEPS.parents[1]
for _p in (STEPS / "common", REASONING / "comparison" / "helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
from lib import write_atomic  # noqa: E402
import target_box as TB  # noqa: E402

HYPOTHESES = REASONING / "hypotheses"
LIVE = ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
POSITIONS = ("both ways", "rise without cost", "rise with cost", "hedge")
RULES = {   # common/hypothesis.md, "There is room when" (one rule per position, a sign or a comparison)
    "hedge": "the portfolio's points in the box during its falls are below zero (a loss to cut)",
    "both ways": "the portfolio's points in the box during its falls are below zero (a loss to cut)",
    "rise without cost": "the box's share of the portfolio's coin-days during the falls is below its share the rest of the time",
    "rise with cost": "never refused by itself: the held strategies' points there are the bar a new one must beat",
}
SPEC = {"subject": "strategies", "measure": "points", "split": ["fall", "box"],
        "filter": {"coins": "all", "sides": "all"}, "baseline": "none", "parts": "all", "test": "none", "seed": 0}


def r(x, nd=4):
    return round(float(x), nd)


# ---------- 1. the place ----------

def observations(portfolio):
    """The comparison tool's observations of the portfolio's strategies (one row per coin-day and strategy: its part of
    the day's return), each labelled with its fall ("fall 1" .. "fall 5", "outside") and its box, and the falls."""
    import compare
    import portfolio_book as pb
    s = compare.read_spec(dict(SPEC, portfolio=str(portfolio)))
    obs, data = compare.load(s)
    falls = compare.falls_of(data.portfolio_day)
    obs = obs.copy()
    obs["fall"] = compare.label(obs, data, "fall", s, falls)
    obs["box"] = compare.label(obs, data, "box", s, falls)
    obs["regime"] = [b.rsplit(", ", 1)[0] for b in obs["box"]]
    listed = [{"fall": f"fall {k}", **f} for k, f in enumerate(pb.falls(data.portfolio_day.sort_index(), compare.FALLS), 1)]
    return obs, listed


def place(obs, falls_listed=None):
    """The place of every box (common/hypothesis.md, "the place": the portfolio's side only): pure, on labelled
    observations (columns day, coin, strategy, value, fall, box, regime)."""
    inside = obs["fall"] != "outside"
    # The box's side is each strategy's own side at the previous close (the comparison tool's `box` label): one
    # coin-day is in every box one of the portfolio's strategies holds it in. A box's coin-days: the coin-days with a
    # row in the box; the whole: every coin-day of the portfolio (the shares of the boxes do not add to 1).
    cd = obs.drop_duplicates(["day", "coin"])
    n_in, n_out = int((cd["fall"] != "outside").sum()), int((cd["fall"] == "outside").sum())
    cb = obs.drop_duplicates(["day", "coin", "box"])
    by_box_in, by_box_out = cb[cb["fall"] != "outside"].groupby("box").size(), cb[cb["fall"] == "outside"].groupby("box").size()
    cr = obs.drop_duplicates(["day", "coin", "regime"])
    reg_in, reg_out = cr[cr["fall"] != "outside"].groupby("regime").size(), cr[cr["fall"] == "outside"].groupby("regime").size()
    pts = (100 * obs.groupby(["box", "fall"]).value.sum())
    strat = (100 * obs.assign(part=["falls" if x else "rest" for x in inside]).groupby(["box", "strategy", "part"]).value.sum())
    fall_names = sorted({f for f in obs["fall"] if f != "outside"}, key=lambda f: int(f.split()[1]))
    boxes = {}
    for box in sorted(set(obs["box"])):
        by_fall = {f: r(pts.get((box, f), 0.0)) for f in fall_names}
        regime = box.rsplit(", ", 1)[0]
        s_rows = {}
        if box in strat.index.get_level_values(0):
            for (st, part), v in strat.loc[box].items():
                s_rows.setdefault(st, {"falls": 0.0, "rest": 0.0})[part] = r(v)
        boxes[box] = {
            "coin_days_falls": int(by_box_in.get(box, 0)), "coin_days_rest": int(by_box_out.get(box, 0)),
            "share_falls": r(by_box_in.get(box, 0) / n_in, 6) if n_in else None,
            "share_rest": r(by_box_out.get(box, 0) / n_out, 6) if n_out else None,
            "points_falls": r(sum(by_fall.values())), "points_by_fall": by_fall,
            "falls_lost_in": sum(v < 0 for v in by_fall.values()),
            "points_rest": r(pts.get((box, "outside"), 0.0)),
            "strategies": dict(sorted(s_rows.items(), key=lambda kv: kv[1]["rest"], reverse=True)),
            # shown beside, never in a rule: the market state alone (every side the portfolio held)
            "regime_share_falls": r(reg_in.get(regime, 0) / n_in, 6) if n_in else None,
            "regime_share_rest": r(reg_out.get(regime, 0) / n_out, 6) if n_out else None,
        }
    return {"coin_days_falls": n_in, "coin_days_rest": n_out, "falls": falls_listed or [], "boxes": boxes}


def place_file(campaign, portfolio):
    """room/C_run/place.json, computed once per campaign (the portfolio's records do not change inside one)."""
    f = STEP / f"{campaign}_run" / "place.json"
    if f.exists():
        p = json.loads(f.read_text())
        if p.get("portfolio") == str(portfolio):
            return p
    obs, listed = observations(portfolio)
    p = {"portfolio": str(portfolio), **place(obs, listed)}
    f.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(f, json.dumps(p, indent=1, default=str) + "\n")
    return p


# ---------- 2. the verdict ----------

def numbers_of(box, p):
    b = p["boxes"].get(box) or {"coin_days_falls": 0, "coin_days_rest": 0, "share_falls": 0.0, "share_rest": 0.0,
                                "points_falls": 0.0, "points_by_fall": {}, "falls_lost_in": 0, "points_rest": 0.0,
                                "strategies": {}}
    return {**b, "coin_days_falls_all_boxes": p["coin_days_falls"], "coin_days_rest_all_boxes": p["coin_days_rest"]}


def bar_line(box, n):
    """The bar a new strategy must beat (common/hypothesis.md, "rise with cost"; written for every position)."""
    held = [k for k, v in n["strategies"].items() if v["rest"] or v["falls"]]
    return (f"In {box}, the strategies the portfolio holds make {n['points_rest']:+.2f} points the rest of the time "
            f"and {n['points_falls']:+.2f} points in its 5 deepest falls (lost in {n['falls_lost_in']} of them), "
            f"carried by {len(held)} held strategies.")


def verdict(position, n):
    """(room: True/False, the rule): one rule per position, a sign or a comparison (no fitted number)."""
    if position in ("hedge", "both ways"):
        return n["points_falls"] < 0, RULES[position]
    if position == "rise without cost":
        return (n["share_falls"] is not None and n["share_rest"] is not None
                and n["share_falls"] < n["share_rest"]), RULES[position]
    if position == "rise with cost":
        return True, RULES[position]
    raise ValueError(f"not a position: {position}")


def judge_hypothesis(h, p):
    n = numbers_of(h["box"], p)
    room, rule = verdict(h["position"], n)
    return {"hypothesis": h["id"], "statement": h.get("statement"), "box": h["box"], "position": h["position"],
            "rule": rule, "room": room, "verdict": "supported" if room else "rejected",
            "bar": bar_line(h["box"], n), "numbers": n, "portfolio": p["portfolio"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(LIVE))
    ap.add_argument("--check", nargs=2, metavar=("BOX", "POSITION"))
    a = ap.parse_args(argv)
    run = STEP / f"{a.campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    p = place_file(a.campaign, a.portfolio)
    if a.check:
        box = TB.parse_box(a.check[0])
        if not box or a.check[1] not in POSITIONS:
            sys.exit(f"not a box and a position: {a.check}")
        name = TB.box_name({"regime": box[0], "side": box[1]})
        v = judge_hypothesis({"id": "check", "box": name, "position": a.check[1]}, p)
        slug = re.sub(r"[^a-z]+", "_", f"{name} {a.check[1]}").strip("_")
        write_atomic(run / f"check_{slug}.json", json.dumps(v, indent=1) + "\n")
        print(f"room check: {name}, {a.check[1]}: {v['verdict']} ({v['rule']})")
        return [v]
    out = []
    for f in sorted((HYPOTHESES / f"{a.campaign}_run").glob("H[0-9]*.json")):
        h = json.loads(f.read_text())
        if h.get("status") != "open" or (run / f.name).exists():
            continue
        v = judge_hypothesis(h, p)
        write_atomic(run / f.name, json.dumps(v, indent=1, ensure_ascii=False) + "\n")
        out.append(v)
    print(f"room {a.campaign}: {len(out)} verdicts, {sum(v['room'] for v in out)} with room, "
          f"{sum(not v['room'] for v in out)} without")
    return out


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
