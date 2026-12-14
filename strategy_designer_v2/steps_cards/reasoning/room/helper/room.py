"""Room (the reasoning layer's step 3; card: ../card.md; the rules: common/hypothesis.md, "The one check before
research: is there room?"). Code only, no model call.

  VENV reasoning/room/helper/room.py --campaign C [--portfolio P]
  VENV reasoning/room/helper/room.py --campaign C --pairs [--portfolio P]
  VENV reasoning/room/helper/room.py --campaign C --check "falling agitated, long" "rise without cost"

Since 2026-12-14 (adjustments A1 and A2, runs/REASONING_LAYER_V2_TEST_RUN.md): `--pairs` checks the room of every
(box, position) pair first (room/C_run/pairs.json), before step 2 writes; each of the 5 falls is one case: room when the
rule holds in more falls than not (at least 3 of 5), never on the falls' days pooled.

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
RULES = {   # common/hypothesis.md, "There is room when": the strengths, medians across the loss periods (each period one
            # case; the median's sign is the 3-of-5 majority, its size how strong the need is; the operator, 2026-12-14)
    "hedge": "the loss strength is above zero: the median share of a loss period's loss carried by the market type",
    "both ways": "the loss strength is above zero: the median share of a loss period's loss carried by the market type",
    "rise without cost": "the away strength is above zero: the market type's median absence during a loss period against its usual presence",
    "rise with cost": "never refused by itself: the held strategies' points there are the bar a new one must beat",
}
SPEC = {"subject": "strategies", "measure": "points", "split": ["fall", "box"],
        "filter": {"coins": "all", "sides": "all"}, "baseline": "none", "parts": "all", "test": "none", "seed": 0}


def r(x, nd=4):
    return round(float(x), nd)


# ---------- 1. the place ----------

def observations(portfolio):
    """The portfolio in the frame that sets its size (since 2026-12-14, `runs/NEED_STEP_RERUN_RUN.md`: "the portfolio's
    falls" are the falls of the series whose worst fall sets the size; the judge measured that the portfolio's own 24
    coins and the sizing's frame can disagree). The sizing's own code (`sizing.md`, combine/helper/sizing.py): the books'
    returns on the common records' coins (`Book.common_records`), weighted (`sizing.combined`, here kept book by book),
    at the coin factors and the correlation factor `sizing.factors` measures, the coins averaged day by day
    (`sizing.at_coin_factors`); the 5 deepest falls of that daily series (`compare.falls_of`). One row per coin-day and
    book: its term of the day's return in that frame (the terms of a day sum to the series), labelled with its fall
    ("fall 1" .. "fall 5", "outside") and its box: the coin's regime at the previous close (`compare.coin_regime_prev`)
    and the side of the book's previous-close position."""
    import numpy as np
    import pandas as pd
    import compare
    import portfolio_book as pb
    import sizing as sz
    B = pb.Book(538.0, portfolio)
    R, P, w = B.common_records()
    f = sz.factors(R, P, w, [c + "USD" for c in B.coins])
    cf, corr = f["coin_factor"], f["correlation_factor"]
    ret = sz.combined(R, w)
    ret = ret[ret.index.get_level_values("coin").isin(list(cf))]
    _, day = sz.at_coin_factors(ret, cf)
    series = day * corr
    falls = compare.falls_of(series)
    listed = [{"fall": f"fall {k}", **x} for k, x in enumerate(pb.falls(series.sort_index(), compare.FALLS), 1)]
    ix = ret.index
    coins = ix.get_level_values("coin")
    n_day = pd.Series(1, index=ix).groupby(level="day").transform("size").to_numpy()
    scale = pd.Series(cf).reindex(coins).to_numpy() * corr / n_day
    terms = (R.loc[ix] * w).mul(scale, axis=0)
    pos = P.loc[ix]
    long = terms.stack(future_stack=True).rename("value").reset_index()
    long.columns = ["day", "coin", "strategy", "value"]
    side = pos.stack(future_stack=True).to_numpy()
    long["side"] = np.where(side > 0, "long", np.where(side < 0, "short", "flat"))
    long = long[long.value.notna()].reset_index(drop=True)
    long["coin"] = long.coin.str[:-3]
    reg = compare.coin_regime_prev(long[["day", "coin"]].drop_duplicates())
    long = long.merge(reg[["day", "coin", "regime"]], on=["day", "coin"], how="left")
    long["regime"] = long.regime.fillna("unknown")
    long["box"] = long.regime + ", " + long.side
    long["fall"] = long.day.map(lambda d: falls.get(d, "outside"))
    check = long.groupby("day").value.sum().reindex(series.index).fillna(0.0)
    assert float((check - series).abs().max()) < 1e-9, "the terms do not sum to the sizing's series"
    return long[["day", "coin", "strategy", "value", "fall", "box", "regime"]], listed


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
    n_by_fall = cd[cd["fall"] != "outside"].groupby("fall").size()
    reg_fall = cr[cr["fall"] != "outside"].groupby(["regime", "fall"]).size()
    reg_pts = (100 * obs.groupby(["regime", "fall"]).value.sum())
    by_box_fall = cb[cb["fall"] != "outside"].groupby(["box", "fall"]).size()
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
            "coin_days_by_fall": {f: int(by_box_fall.get((box, f), 0)) for f in fall_names},
            "share_by_fall": {f: r(by_box_fall.get((box, f), 0) / n_by_fall[f], 6) if n_by_fall.get(f) else None
                              for f in fall_names},
            "falls_lost_in": sum(v < 0 for v in by_fall.values()),
            "points_rest": r(pts.get((box, "outside"), 0.0)),
            "strategies": dict(sorted(s_rows.items(), key=lambda kv: kv[1]["rest"], reverse=True)),
            # shown beside, never in a rule: the market state alone (every side the portfolio held)
            "regime_share_falls": r(reg_in.get(regime, 0) / n_in, 6) if n_in else None,
            "regime_share_rest": r(reg_out.get(regime, 0) / n_out, 6) if n_out else None,
        }
    states = {}
    for regime in sorted(set(obs["regime"])):
        by_fall = {f: r(reg_pts.get((regime, f), 0.0)) for f in fall_names}
        states[regime] = {
            "points_by_fall": by_fall, "points_falls": r(sum(by_fall.values())),
            "points_rest": r(reg_pts.get((regime, "outside"), 0.0)),
            "falls_lost_in": sum(v < 0 for v in by_fall.values()),
            "share_by_fall": {f: r(reg_fall.get((regime, f), 0) / n_by_fall[f], 6) if n_by_fall.get(f) else None
                              for f in fall_names},
            "share_rest": r(reg_out.get(regime, 0) / n_out, 6) if n_out else None}
    total = {f: sum(states[s]["points_by_fall"][f] for s in states) for f in fall_names}
    for s, st in states.items():
        st.update(strengths(st, total, fall_names))
    return {"coin_days_falls": n_in, "coin_days_rest": n_out, "fall_names": fall_names, "states": states,
            "coin_days_by_fall": {f: int(n_by_fall.get(f, 0)) for f in fall_names},
            "falls": falls_listed or [], "boxes": boxes}


def strengths(st, total, fall_names):
    """A market type's two strengths (the operator, 2026-12-14: the median across the loss periods, the continuous form
    of the 3-of-5 vote: its sign is the majority, its size how strong the need is; each period one case, P6).
    - loss strength: the median, over the periods, of the share of the period's loss the market type carries (its
      points / the period's points, the period losing; 0 when the period does not lose);
    - away strength: the median, over the periods, of the market type's absence against its usual presence:
      1 - (its share of the period's coin-days / its share the rest of the time); 1 = absent, 0 = as usual, below 0 =
      more present than usual (None when it is never present the rest of the time)."""
    import statistics
    loss = [(st["points_by_fall"][f] / total[f]) if total.get(f, 0) < 0 else 0.0 for f in fall_names]
    rest = st["share_rest"]
    away = [1 - (st["share_by_fall"][f] or 0.0) / rest for f in fall_names] if rest else None
    return {"loss_by_period": [r(x) for x in loss], "loss_strength": r(statistics.median(loss)) if loss else 0.0,
            "away_by_period": [r(x) for x in away] if away else None,
            "away_strength": r(statistics.median(away)) if away else None}


def place_file(campaign, portfolio):
    """room/C_run/place.json, computed once per campaign (the portfolio's records do not change inside one)."""
    f = STEP / f"{campaign}_run" / "place.json"
    if f.exists():
        p = json.loads(f.read_text())
        if p.get("portfolio") == str(portfolio) and p.get("frame") == "sizing" and "strengths" in p:
            return p
    obs, listed = observations(portfolio)
    p = {"portfolio": str(portfolio), "frame": "sizing", "strengths": "medians", **place(obs, listed)}
    f.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(f, json.dumps(p, indent=1, default=str) + "\n")
    return p


# ---------- 2. the verdict ----------

def numbers_of(box, p):
    names = p.get("fall_names") or []
    b = p["boxes"].get(box) or {"coin_days_falls": 0, "coin_days_rest": 0, "share_falls": 0.0, "share_rest": 0.0,
                                "points_falls": 0.0, "points_by_fall": {f: 0.0 for f in names}, "falls_lost_in": 0,
                                "points_rest": 0.0, "coin_days_by_fall": {f: 0 for f in names},
                                "share_by_fall": {f: 0.0 for f in names}, "strategies": {}}
    n = {**b, "coin_days_falls_all_boxes": p["coin_days_falls"], "coin_days_rest_all_boxes": p["coin_days_rest"],
         "falls_count": len(names)}
    rest = n["share_rest"]
    n["falls_rarer"] = sum(1 for f in names if rest and n["share_by_fall"].get(f) is not None and n["share_by_fall"][f] < rest)
    st = (p.get("states") or {}).get(box.rsplit(", ", 1)[0]) or {
        "points_by_fall": {f: 0.0 for f in names}, "points_falls": 0.0, "points_rest": 0.0, "falls_lost_in": 0,
        "share_by_fall": {f: 0.0 for f in names}, "share_rest": 0.0, "loss_strength": 0.0, "away_strength": None}
    srest = st["share_rest"]
    n["state"] = {**st, "falls_rarer": sum(1 for f in names if srest and st["share_by_fall"].get(f) is not None
                                           and st["share_by_fall"][f] < srest)}
    return n


def bar_line(box, n):
    """The bar a new strategy must beat (common/hypothesis.md, "rise with cost"; written for every position)."""
    held = [k for k, v in n["strategies"].items() if v["rest"] or v["falls"]]
    return (f"In {box}, the strategies the portfolio holds make {n['points_rest']:+.2f} points the rest of the time "
            f"and {n['points_falls']:+.2f} points in its {n.get('falls_count', 5)} deepest falls (lost in {n['falls_lost_in']} of them), "
            f"carried by {len(held)} held strategies.")


def periods_text(p):
    return ", ".join(f"{f['peak']} to {f['trough']}" for f in (p.get("falls") or []))


def need(box, position, n, p):
    """The need, one sentence (reasoning/room/card.md, section 0): "I need: ... Because: <the vote's count>"."""
    state, side = box.rsplit(", ", 1)
    st, k = n["state"], n["falls_count"]
    who = f"I need: a {side} strategy that earns in {state} markets"
    lost = (f"in {state} markets the portfolio carried a median {100 * (st.get('loss_strength') or 0):.0f} % of a loss "
            f"period's loss (lost money there in {st['falls_lost_in']} of its {k} loss periods, {st['points_falls']:+.2f} "
            f"points in all)")
    if position == "hedge":
        return f"{who} while the portfolio is falling. Because: {lost}."
    if position == "both ways":
        return f"{who}, both in normal times and while the portfolio is falling. Because: {lost}."
    if position == "rise without cost":
        shares = ", ".join(f"{100 * (st['share_by_fall'].get(f) or 0):.1f} %" for f in p.get("fall_names") or [])
        return (f"{who}, while staying out of the portfolio's loss periods ({periods_text(p)}). Because: {state} markets "
                f"were a median {100 * (st.get('away_strength') or 0):.0f} % less present than usual during a loss period "
                f"({shares} of the portfolio's coin-days in them, against {100 * (st['share_rest'] or 0):.1f} % the rest "
                f"of the time).")
    return (f"{who} more than it adds to the portfolio's loss periods. Because: {bar_line(box, n)}")


def more_than_not(count, n_falls):
    """In more falls than not: at least 3 of 5 (a count across the falls, each fall one case: P6, A2)."""
    return n_falls > 0 and count > n_falls / 2


def strength(position, n):
    """The size of the need for a position (0 to 1; None for "rise with cost", which has a bar, not a strength)."""
    if position in ("hedge", "both ways"):
        return max(0.0, n["state"].get("loss_strength") or 0.0)
    if position == "rise without cost":
        return max(0.0, n["state"].get("away_strength") or 0.0)
    return None


def verdict(position, n):
    """(room: True/False, the rule): one rule per position, a count across the falls (no fitted number)."""
    if position in ("hedge", "both ways"):
        return (n["state"].get("loss_strength") or 0.0) > 0, RULES[position]
    if position == "rise without cost":
        return (n["state"].get("away_strength") or 0.0) > 0, RULES[position]
    if position == "rise with cost":
        return True, RULES[position]
    raise ValueError(f"not a position: {position}")


def judge_hypothesis(h, p):
    n = numbers_of(h["box"], p)
    room, rule = verdict(h["position"], n)
    return {"hypothesis": h["id"], "statement": h.get("statement"), "box": h["box"], "position": h["position"],
            "rule": rule, "room": room, "verdict": "supported" if room else "rejected",
            "need": need(h["box"], h["position"], n, p) if room else None, "strength": strength(h["position"], n),
            "bar": bar_line(h["box"], n), "numbers": n, "portfolio": p["portfolio"]}


def pairs(p):
    """The room of every (box, position) pair (A1: checked first, by code): 12 boxes x 4 positions."""
    out = []
    for regime, side in TB.BOXES:
        box = f"{regime}, {side}"
        n = numbers_of(box, p)
        for pos in POSITIONS:
            room, rule = verdict(pos, n)
            out.append({"box": box, "position": pos, "room": room, "rule": rule, "bar": bar_line(box, n),
                        "need": need(box, pos, n, p) if room else None, "strength": strength(pos, n),
                        "loss_strength": n["state"].get("loss_strength"), "away_strength": n["state"].get("away_strength"),
                        "state_falls_lost_in": n["state"]["falls_lost_in"], "state_falls_rarer": n["state"]["falls_rarer"],
                        "state_points_by_fall": n["state"]["points_by_fall"], "state_share_by_fall": n["state"]["share_by_fall"],
                        "state_share_rest": n["state"]["share_rest"],
                        "falls_lost_in": n["falls_lost_in"], "falls_rarer": n["falls_rarer"], "falls_count": n["falls_count"],
                        "points_by_fall": n["points_by_fall"], "points_rest": n["points_rest"],
                        "share_by_fall": n["share_by_fall"], "share_rest": n["share_rest"]})
    return out


def pairs_file(campaign, portfolio):
    """room/C_run/pairs.json: every pair's verdict with its numbers, rejected ones included."""
    p = place_file(campaign, portfolio)
    out = pairs(p)
    write_atomic(STEP / f"{campaign}_run" / "pairs.json", json.dumps({"portfolio": str(portfolio), "pairs": out}, indent=1) + "\n")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(LIVE))
    ap.add_argument("--check", nargs=2, metavar=("BOX", "POSITION"))
    ap.add_argument("--pairs", action="store_true", help="every (box, position) pair's room (A1), room/C_run/pairs.json")
    a = ap.parse_args(argv)
    run = STEP / f"{a.campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    p = place_file(a.campaign, a.portfolio)
    if a.pairs:
        out = pairs_file(a.campaign, a.portfolio)
        print(f"room {a.campaign}: {sum(x['room'] for x in out)} of {len(out)} pairs with room")
        return out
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
