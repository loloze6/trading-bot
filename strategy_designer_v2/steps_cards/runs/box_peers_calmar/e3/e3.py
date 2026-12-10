"""E3 (run card: ../../BOX_PEERS_CALMAR_RUN.md; expected outcomes: expected.md): rule 5 shares each box's money among
its strategies in proportion to each one's gain per day held in that box (0 at or below 0), read on chosen_on only,
instead of equally; rules 1 to 4 as today. Judged by the replay frame's rule from 2022, described on all years, and
measured by combine's own step 11.

    VENV_PYTHON strategy_designer_v2/steps_cards/runs/box_peers_calmar/e3/e3.py [--out e3.json]

Everything but the weights is the step's own code: `update.cells` and `update.select` (rules 1 to 5 today), the box
reader's coin-days and regimes (`lib.coin_days`, `boxes.day_regimes`), `replay.judge_rows` and `replay.judge_from`
(the judge's frame: `judge.evaluate` on `portfolio_book`), `update.measure` (step 11), `combine.portfolio`,
`update.at_fall`, `combine.stats`.

Why this cannot leak: the gains are read on positions whose next day (the day they earn) is on or before chosen_on's
end; the weights are fixed once from them; the judge part starts the day after chosen_on (judge_from). Rules 1 to 4
read the whole common record, as today's rules do: the same for the base and for E3, so they do not separate them.
"""
import argparse, json, sys, time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
for _p in (STEPS / "common", STEPS / "reasoning/judge/helper", STEPS / "reasoning/replay/helper",
           STEPS / "orchestration/combine/helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

CHOSEN_ON = ["2016-01-01", "2021-12-31"]
V8 = STEPS / "orchestration/combine/portfolios/v8/portfolio.json"


# ---- the measure: gain per day held in each box, on chosen_on ------------------------------------------------------
def box_days(record, data=None):
    """The book's days in a position, by box, as the box reader reads them (`boxes.read_book`): its coin-days, the
    regime at the close, what the position held at that close earned the next day, the side. Plus the known days."""
    import boxes as bx
    from lib import coin_days
    b = coin_days(record)
    if b is None or b.empty:
        return None, None
    b["regime"] = bx.day_regimes(b, record, bx.DATA if data is None else data)
    g = b.groupby(["coin", "window"])
    b["next_return"] = g.value.shift(-1) / b.value - 1
    b["next_day"] = g.day.shift(-1)
    known = b[b.regime.notna()]
    held = known[known.position.abs() > 1e-9].copy()
    held["side"] = held.position.gt(0).map({True: "long", False: "short"})
    return held, known


def box_gains(record, end=None, data=None):
    """{(regime, side): {"gain", "days", "t", "position", "swing"}} for the book's days in a position whose next day
    is on or before `end` (every day when None): gain = the mean next-day return (boxes.csv's `return` when end is
    None), position = the mean absolute position held, swing = the standard deviation of the next-day return. Also the
    share of its known days it holds a position, and the standard deviation of its return over every known day (a
    day flat earning 0: what the parked risk factor read)."""
    import boxes as bx
    held, known = box_days(record, data)
    if held is None:
        return None
    if end is not None:
        e = pd.Timestamp(end)
        held = held[held.next_day.notna() & (held.next_day <= e)]
        known = known[known.next_day.notna() & (known.next_day <= e)]
    out = {}
    for p, s in bx.BOXES:
        x = held[(held.regime == p) & (held.side == s)]
        out[(p, s)] = {"gain": float(x.next_return.mean()) if len(x) else None, "days": int(len(x)),
                       "t": bx.t_of(x.next_return), "position": float(x.position.abs().mean()) if len(x) else None,
                       "swing": float(x.next_return.std()) if len(x) > 1 else None}
    every = known.assign(r=np.where(known.position.abs() > 1e-9, known.next_return, 0.0)).r
    return {"boxes": out, "held_share": len(held) / len(known) if len(known) else None,
            "every_day_swing": float(every.std()) if len(every) > 1 else None}


# ---- the rule: shares, then one weight per strategy ----------------------------------------------------------------
def shares(boxes, gains):
    """Each box's money shared in proportion to its strategies' gains there (0 at or below 0, or unknown); a box
    where none earns above 0: shared equally (rule 5 today). `boxes`: {key: [(regime, side)]}; `gains`:
    {key: {(regime, side): gain or None}}. Returns ({box: {key: share}}, [boxes shared equally])."""
    members = {}
    for k, bs in boxes.items():
        for b in bs:
            members.setdefault(b, []).append(k)
    out, equal = {}, []
    for b, ks in members.items():
        g = {k: max(gains[k].get(b) or 0.0, 0.0) for k in ks}
        tot = sum(g.values())
        if tot > 0:
            out[b] = {k: v / tot for k, v in g.items()}
        else:
            out[b] = {k: 1 / len(ks) for k in ks}
            equal.append(b)
    return out, equal


def weights(boxes, sh, how="most_crowded"):
    """One weight per strategy from its shares. most_crowded (the rule): its share in the box with the most
    strategies among its boxes (several tied: the smallest of its shares there); rule 5 today is this at equal
    shares. min_all (a variant, shown): the smallest of its shares over all its boxes."""
    n = {b: len(v) for b, v in sh.items()}
    out = {}
    for k, bs in boxes.items():
        if how == "most_crowded":
            top = max(n[b] for b in bs)
            out[k] = min(sh[b][k] for b in bs if n[b] == top)
        elif how == "min_all":
            out[k] = min(sh[b][k] for b in bs)
        else:
            raise ValueError(how)
    return out


def box_sums(boxes, w):
    """The sum of the weights of each box's strategies (rule 5 today keeps it at most 1)."""
    s = {}
    for k, bs in boxes.items():
        for b in bs:
            s[b] = s.get(b, 0.0) + w.get(k, 0.0)
    return s


# ---- the run -------------------------------------------------------------------------------------------------------
def step11(w, rows, split):
    """Combine's own portfolio measures for weights w: step 11 (update.measure, all years), and the same functions
    on the days from `split`."""
    import combine as cb
    import update as up
    keep = {k: v for k, v in w.items() if v > 0}
    m = up.measure(keep, rows)
    m.pop("above_0", None)
    day, _ = cb.portfolio(keep, rows, up.COMMON)
    hold = up.holding(keep, rows)
    same = day.index.intersection(hold.index)
    day, hold = day.loc[same], hold.loc[same]
    d2, h2 = day[day.index >= pd.Timestamp(split)], hold[hold.index >= pd.Timestamp(split)]
    m["from_split"] = {"this version": {**cb.stats(d2), up.AT_FALL: up.at_fall(d2)}, up.HOLDING: cb.stats(h2),
                       "ready": bool(cb.sharpe(d2) > cb.sharpe(h2)), "from": str(split)}
    return m


def rank_corr(a, b):
    a, b = pd.Series(a, dtype=float), pd.Series(b, dtype=float)
    ok = a.notna() & b.notna()
    return round(float(a[ok].rank().corr(b[ok].rank())), 3) if ok.sum() > 2 else None


def run(out):
    import combine as cb
    import update as up
    import portfolio_book as pb
    import replay as rp
    t0 = time.time()
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    keys = json.loads(V8.read_text())["candidates"]
    c = up.cells(rows, keys)
    _, w_today, boxes, crowd, log = up.select(keys, rows, c=c)
    boxes = {k: list(map(tuple, boxes[k])) for k in w_today}
    spec = {"part": "rule5 by gain per day held (E3)", "portfolio": None, "chosen_on": CHOSEN_ON}
    split = rp.judge_from(spec)
    res = {"run": "E3", "chosen_on": CHOSEN_ON, "judge_from": split, "inputs": {"candidates": len(keys), "admitted": len(w_today)}}
    print("rules 1-4 today:", len(w_today), "admitted", round(time.time() - t0), "s", flush=True)

    # the gains: every day (the check against boxes.csv) and chosen_on (what E3 reads)
    allg, g6 = {}, {}
    for k in w_today:
        rec = up.record_dir(rows[k])
        allg[k] = box_gains(rec)
        g6[k] = box_gains(rec, CHOSEN_ON[1])
    diffs = []
    for _, x in c[c.key.isin(set(w_today)) & c.regime.notna()].iterrows():
        mine, theirs = allg[x.key]["boxes"][(x.regime, x.box_side)]["gain"], x["return"]
        if not ((mine is None and pd.isna(theirs)) or (mine is not None and abs(mine - theirs) < 1e-12)):
            diffs.append([pb.short(x.key), x.regime, x.box_side, mine, theirs])
    res["check_gain_equals_boxes_csv"] = {"pairs": int((c.key.isin(set(w_today)) & c.regime.notna()).sum()), "differences": diffs}
    print("check vs boxes.csv:", len(diffs), "differences", round(time.time() - t0), "s", flush=True)

    gains = {k: {b: v["gain"] for b, v in g6[k]["boxes"].items()} for k in w_today}
    sh, equal = shares(boxes, gains)
    w_e3 = weights(boxes, sh, "most_crowded")
    w_min = weights(boxes, sh, "min_all")
    res["boxes_shared_equally"] = [" ".join(b) for b in equal]
    res["no_day_before_2022"] = [[pb.short(k), " ".join(b)] for k in w_today for b in boxes[k] if not g6[k]["boxes"][b]["days"]]

    # the table: each (strategy, box), and each strategy
    pairs = []
    for k in w_today:
        for b in boxes[k]:
            v = g6[k]["boxes"][b]
            pairs.append({"strategy": pb.short(k), "box": " ".join(b), "strategies_in_box": len(sh[b]),
                          "gain_bp_2016_21": None if v["gain"] is None else round(v["gain"] * 1e4, 2),
                          "days_2016_21": v["days"], "t_2016_21": None if v["t"] is None else round(v["t"], 2),
                          "position": None if v["position"] is None else round(v["position"], 3),
                          "swing_pct": None if v["swing"] is None else round(v["swing"] * 100, 2),
                          "share_today": round(1 / len(sh[b]), 4), "share_e3": round(sh[b][k], 4),
                          "gain_bp_all_years": None if allg[k]["boxes"][b]["gain"] is None else round(allg[k]["boxes"][b]["gain"] * 1e4, 2),
                          "held_share": round(g6[k]["held_share"], 3)})
    res["pairs"] = pairs
    res["weights"] = [{"strategy": pb.short(k), "key": k, "boxes": len(boxes[k]), "most_crowded_box": max(len(sh[b]) for b in boxes[k]),
                       "today": round(w_today[k], 4), "e3": round(w_e3[k], 4), "variant_min_all": round(w_min[k], 4),
                       "held_share_2016_21": round(g6[k]["held_share"], 3),
                       "every_day_swing_pct": round(g6[k]["every_day_swing"] * 100, 3)}
                      for k in sorted(w_today, key=lambda k: -w_e3[k])]
    res["sums"] = {"today": round(sum(w_today.values()), 4), "e3": round(sum(w_e3.values()), 4), "variant_min_all": round(sum(w_min.values()), 4)}
    res["largest_box_sum"] = {n: max(box_sums(boxes, w).items(), key=lambda x: x[1]) for n, w in
                              (("today", w_today), ("e3", w_e3), ("variant_min_all", w_min))}
    res["largest_box_sum"] = {n: [" ".join(b), round(v, 4)] for n, (b, v) in res["largest_box_sum"].items()}

    # the traps (expected E3-2, E3-3, E3-4), on the (strategy, box) pairs and on the strategies
    P = pd.DataFrame(pairs)
    W = pd.DataFrame(res["weights"])
    nz = W.e3[W.e3 > 0]
    res["traps"] = {
        "gain_vs_held_share (pairs)": rank_corr(P.gain_bp_2016_21, P.held_share),
        "gain_vs_position (pairs)": rank_corr(P.gain_bp_2016_21, P.position),
        "gain_vs_swing (pairs)": rank_corr(P.gain_bp_2016_21, P.swing_pct),
        "e3_weight_vs_held_share (strategies)": rank_corr(W.e3, W.held_share_2016_21),
        "risk_factor_form_vs_held_share (strategies): 1/every-day swing": rank_corr(1 / W.every_day_swing_pct, W.held_share_2016_21),
        "e3_largest_over_smallest_nonzero": round(float(nz.max() / nz.min()), 2) if len(nz) else None,
        "e3_weights_at_0": int((W.e3 == 0).sum()), "variant_weights_at_0": int((W.variant_min_all == 0).sum()),
        "pairs_t_below_2": int((P.t_2016_21.abs() < 2).sum()), "pairs": len(P),
        "pairs_gain_at_or_below_0": int((P.gain_bp_2016_21 <= 0).sum()),
        "gain_sign_2016_21_kept_on_all_years": int(((P.gain_bp_2016_21 > 0) == (P.gain_bp_all_years > 0)).sum()),
        "gain_2016_21_vs_2022_26_rank (pairs)": None}
    print("traps", res["traps"], round(time.time() - t0), "s", flush=True)

    # gains after the choice (2022 on), to see whether the ranking carries: gain on days whose next day > chosen_on end
    later = []
    for k in w_today:
        held, _ = box_days(up.record_dir(rows[k]))
        h = held[held.next_day.notna() & (held.next_day > pd.Timestamp(CHOSEN_ON[1]))]
        for b in boxes[k]:
            x = h[(h.regime == b[0]) & (h.side == b[1])]
            later.append(float(x.next_return.mean()) * 1e4 if len(x) else None)
    P["gain_bp_2022_26"] = [None if v is None else round(v, 2) for v in later]
    for p, v in zip(res["pairs"], P.gain_bp_2022_26):
        p["gain_bp_2022_26"] = v
    res["traps"]["gain_2016_21_vs_2022_26_rank (pairs)"] = rank_corr(P.gain_bp_2016_21, P.gain_bp_2022_26)
    # within a box: does the box's best on 2016-21 stay above the box's mean later?
    carry = []
    for b, g in P.groupby("box"):
        g = g.dropna(subset=["gain_bp_2016_21", "gain_bp_2022_26"])
        if len(g) >= 3:
            carry.append(rank_corr(g.gain_bp_2016_21, g.gain_bp_2022_26))
    res["traps"]["within_box_rank_corr_2016_21_vs_2022_26 (boxes with 3+)"] = carry

    # the judge's frame (replay.judge_rows), today's rule 5 as the base
    by = {"e3_most_crowded": {"weights": w_e3}, "variant_min_all": {"weights": {k: v for k, v in w_min.items() if v > 0}}}
    rows_j, v, joined = rp.judge_rows(spec, by, list(by), {"weights": w_today})
    import judge as jg
    res["judge"] = rows_j
    res["joined"] = joined
    base = rows_j[0]
    res["verdict_e3"] = jg.verdict([rows_j[1]], base)
    res["verdict_variant"] = jg.verdict([rows_j[2]], base)
    print("judge", res["verdict_e3"], round(time.time() - t0), "s", flush=True)

    # combine's own measures (step 11), all years and from 2022
    res["step11"] = {"today": step11(w_today, rows, split), "e3": step11(w_e3, rows, split),
                     "variant_min_all": step11(w_min, rows, split)}
    res["seconds"] = round(time.time() - t0, 1)
    Path(out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print("written", out, res["seconds"], "s")
    return res


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("--out", default=str(HERE / "e3.json"))
    run(a.parse_args().out)


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
