"""why: the reasoning layer's why step (card: ../card.md). Code only, no model call.

  VENV reasoning/why/helper/why.py --campaign C [--portfolio P]

Why does the portfolio lose money? A chain of measured "why / because", from the portfolio's result down to the first
"because" that names an element of the held strategies' design (their config). Reads the decisions frame
(decisions.py: the engine's full records, the explore half, the sizing's frame) and the measures (chain.py). Writes
why/C_run/chain.md, chain.json.

Why this cannot leak: a description of finished records; no day after 2021-12-31 and no final coin is read; every
decision is the one taken at the previous close.
"""
import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
sys.path.insert(0, str(HERE))
import decisions as D  # noqa: E402
import chain as C  # noqa: E402
import coin_traits as K  # noqa: E402

LIVE = D.ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
SIDE = {True: "long", False: "short"}
MOVE = {"fell hard": "falls hard", "fell": "falls", "rose": "rises", "rose hard": "rises hard", "flat": "is flat"}


def falls_days(x):
    """The days of the falls that set the size: the 5 deepest falls of the frame's daily series (the need step's
    falls, `compare.falls_of`)."""
    import compare
    falls = compare.falls_of(x.groupby("day").value.sum().sort_index())
    return [d for d, f in falls.items() if f != "outside"]


def net(rows, bands):
    """Net exposure per day over the bands (weighted by their days)."""
    r = [b for b in rows if b["market"] in bands and b["days"]]
    n = sum(b["days"] for b in r)
    return sum(b["net exposure per day"] * b["days"] for b in r) / n if n else 0.0


def name(short, elements):
    """A strategy's code and its idea's name, readable (e.g. 001-01.a1.c1 high-rsi-trend-continuation)."""
    rid = elements.get(short, {}).get("id", "")
    idea = rid.rsplit("_", 1)[0].split("_")[-1].split(".")[-1] if rid else ""
    return f"{short} ({idea.replace('-', ' ')})" if idea else short


def verdict(ratio, t):
    """Plain words for a decision compared before the costly and the opposite moves (common/verdicts.md's |t| >= 2)."""
    if ratio is None:
        return "no position before those moves"
    if not C.tells_apart(t):
        return f"holds as much before them (keeps {ratio:.2f}, t {t:+.1f})"
    return (f"holds less before them but keeps {ratio:.2f} (t {t:+.1f})" if ratio < 1
            else f"holds more before them ({ratio:.2f}, t {t:+.1f})")


def pct(v):
    """A share in plain words (no data: 'no case')."""
    return "no case" if v is None else f"{v:.0%}"


def why_of(claim):
    """The next level's question: the previous level's claim, word for word (card, section 4)."""
    return f'Why "{claim}"?'


def build(x, elements):
    """The chain (card, sections 4 to 6). Each level: a claim (the "because", short), its counts, and the measures;
    the next level asks why of the claim, word for word. Nothing is filtered: every term, kind of part and strategy
    stays in the measures, ordered by size; the claims speak of the whole portfolio through splits that add up.
    Level 1's largest losing term (side held, coins chosen, costs) chooses the cases of levels 2 and 3."""
    x = C.with_groups(x)
    fdays = falls_days(x)
    terms_l, terms_f = C.losing_terms(x), C.losing_terms(x, fdays)
    n_losing = int((x.groupby("day").value.sum() < 0).sum())
    counts0 = (f"on its {n_losing} losing days it loses {-terms_l['points']:.1f} points: "
               + ", ".join(f"{k} {terms_l[k]:+.1f}" for k in C.TERMS)
               + f"; in the falls that set the size, {-terms_f['points']:.1f} points: " + ", ".join(f"{k} {terms_f[k]:+.1f}" for k in C.TERMS))
    term = min(C.TERMS, key=lambda k: terms_l[k])                     # the largest losing term (an order, not a cut)
    q1 = "Why does the portfolio lose money?"
    if term not in C.GROUPS_OF:
        return [{"why": q1, "claim": f"its {term} carry the loss", "counts": counts0,
                 "measures": {"losing days": terms_l, "the falls that set the size": terms_f},
                 "stop": f"{term}: not measured further yet (hypothesis)"}]
    by = C.GROUPS_OF[term]
    l1, f1 = C.level1(x, by=by), C.level1(x, fdays, by=by)
    costly, opposite = l1["costly"], l1["opposite"]
    cdays = sum(r["days"] for r in l1["by_market"] if r["market"] in costly)
    held = SIDE[C.exposure_by_kind(x, costly, opposite, by)["total"]["before the costly moves"] > 0]
    what = {"market": "the market", "relative": "its coins against the market"}[by]
    moves = " or ".join(MOVE[b] for b in costly)
    term_c = sum(r[term] for r in l1["by_market"] if r["market"] in costly)
    claim1 = f"it is {held} when {what} {moves}"
    counts1 = (f"the {term} loses {-term_c:.1f} points on those {cdays} days "
               f"({'the same' if terms_f[term] < 0 else 'not the same'} in the falls that set the size: {term} {terms_f[term]:+.1f}); "
               + counts0)
    # on which coins (2026-12-16, the operator: side and coins are complementary): the position's loss in those moves
    # split by fixed coin characteristics; a characteristic is named when it tells apart there, in the falls that set
    # the size and in each half (rules 8, 9); the next levels then read those coins (rule 6: the cases of the claim)
    x = K.with_groups(x if "follow" in x else K.with_traits(x))
    table, found, kept_ = K.robust(x, C.groups(x, by).isin(costly), fdays, [(a, b) for _, a, b in C.HALVES])
    coins_level = {"every characteristic": table, "tells apart": found, "named (holds in the falls and each half)": kept_}
    # the loss in the worst falls, the need's metric (one computation; the need reads it): level 1's term on the days
    # of the portfolio's five deepest falls, by kind, by fall, by strategy, on each coin group named, in each half
    tkey = "side" if term == "side" else "relative"
    lab = C.fall_labels(x)
    wfl = C.worst_falls_loss(x, tkey, lab)
    wfl["by coin group"] = [{"coins": K.phrase(f), "characteristic": f["characteristic"], "group": f["group"], "column": f["column"],
                             **{k: v for k, v in C.worst_falls_loss(x[K.in_group(x, f)], tkey, lab).items() if k in ("points", "by kind")}}
                            for f in kept_]
    for g in wfl["by coin group"]:
        g["share of the total"] = round(g["points"] / wfl["points"], 2) if wfl["points"] else None
    wfl["by half, its own five deepest falls"] = {}
    for n, a, b in C.HALVES:
        h = C.worst_falls_loss(x[(x.day >= a) & (x.day <= b)], tkey)
        wfl["by half, its own five deepest falls"][n] = {"points": h["points"], "days": h["days"]}
    if kept_:
        f0 = kept_[0]
        ph = [K.phrase(f) for f in kept_]
        claim1 += ", mostly on " + (", ".join(ph[:-1]) + " and " + ph[-1] if len(ph) > 1 else ph[0])
        counts1 += ("; on which coins: " + "; ".join(
            f"{K.phrase(f)} carry {f['points']:+.1f} points with {f['share of the exposure']:.0%} of the exposure, "
            f"losing {f['loss per unit of risk']:+.2f} usual moves per unit of risk against the others (t {f['t']})" for f in kept_)
            + f"; the next levels read {K.phrase(f0)}")
        x = x[K.in_group(x, f0)]
    ek = C.exposure_by_kind(x, costly, opposite, by)
    tot = ek["total"]
    keep = tot["kept"]
    claim2 = f"its strategies keep {pct(keep)} of their {held} exposure before {what} {moves}"
    counts2 = (f"net exposure {tot['before the costly moves']:.3f} per day before those moves against "
               f"{tot['before the opposite moves']:.3f} before the opposite moves (t {tot['t']}); by half: "
               + "; ".join(f"{n} {pct(v['total']['kept'])}" for n, v in
                           {n: C.exposure_by_kind(x[(x.day >= a) & (x.day <= b)], costly, opposite, by) for n, a, b in C.HALVES}.items()))
    kinds = [(k, ek[k]) for k in ("signals", "holding periods", "the trade gate")]
    kinds.sort(key=lambda kv: -abs(kv[1]["share of the exposure before the costly moves"] or 0))
    claim3 = "of that exposure, " + ", ".join(
        f"{v['share of the exposure before the costly moves']:.0%} is held by {k}, which keep {v['kept']:.0%} of it"
        if k != "the trade gate" else f"{v['share of the exposure before the costly moves']:.0%} by {k}, which keeps {v['kept']:.0%}"
        for k, v in kinds if v["share of the exposure before the costly moves"] is not None and v["kept"] is not None)
    halves = {n: C.exposure_by_kind(x[(x.day >= a) & (x.day <= b)], costly, opposite, by) for n, a, b in C.HALVES}
    falls = C.exposure_by_kind(x[x.day.isin(fdays)], costly, opposite, by)
    counts3 = ("; ".join(f"{n}: signals keep {v['signals']['kept']}, holding periods keep {v['holding periods']['kept']}"
                         for n, v in halves.items())
               + f"; the loss in those moves: " + ", ".join(f"{k} {v:+.1f}" for k, v in C.loss_by_kind(x, costly, by).items()))
    strategies = C.exposure_by_strategy(x, costly, opposite, by)
    for r in strategies:
        el = elements.get(r["strategy"], {})
        r["name"] = name(r["strategy"], elements)
        r["holding period"] = f"{el.get('holding_bars')} bars of {el.get('bar')}"
        r["components"] = el.get("components", {})
    chain = [
        {"why": q1, "claim": claim1, "counts": counts1, "term": term, "groups": by,
         "measures": {"losing days": terms_l, "the falls that set the size": terms_f, "by what happened": l1,
                      "by what happened, in the falls that set the size": f1, "on which coins": coins_level,
                      "the loss in the worst falls": wfl}},
        {"why": why_of(claim1), "claim": claim2, "counts": counts2,
         "measures": {"exposure": tot, "every strategy": C.level2(x, costly, opposite, by, "opposite")}},
        {"why": why_of(claim2), "claim": claim3, "counts": counts3,
         "measures": {"exposure by kind": ek, "by half": halves, "in the falls that set the size": falls,
                      "every strategy": strategies, "loss by kind": C.loss_by_kind(x, costly, by),
                      "loss by part": C.parts_of_loss(x, costly, by),
                      "loss by kind in the worst falls": (wfl["by coin group"][0]["by kind"] if wfl["by coin group"] else wfl["by kind"])},
         "stop": "names elements of the config: the signals (components) and the holding periods"},
    ]
    return chain


def markdown(chain, info):
    L = [f"# Why, {info['portfolio']} (explore half, {info['days']} days, {len(info['coins'])} coins)", "", "## The chain", ""]
    for k, lv in enumerate(chain, 1):
        L += [f"{k}. **{lv['why']}** Because **{lv['claim']}**.", f"   Counts: {lv['counts']}."]
        if lv.get("stop"):
            L.append(f"   Stop: {lv['stop']}.")
    L.append("")
    if len(chain) < 3:
        return "\n".join(L) + "\n"
    L += ["## Level 1: the portfolio by what the market did (points)", "",
          "| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['market']} | {r['days']} | {r['points']:+.2f} | {r['side']:+.2f} | {r['coins chosen']:+.2f} | {r['costs and within-day']:+.2f} | {r['net exposure per day']} |"
          for r in chain[0]["measures"]["by what happened"]["by_market"]]
    ek = chain[2]["measures"]["exposure by kind"]
    oc = chain[0]["measures"].get("on which coins") if chain else None
    if oc:
        L += ["", "## On which coins: the position's points in the costly moves, by coin characteristic (each splits the total)", "",
              "| Characteristic | Group | Points | Share of the exposure | Loss per unit of risk | t |", "|---|---|---|---|---|---|"]
        for c, rows in oc["every characteristic"].items():
            L += [f"| {c} | {r['group']} | {r['points']:+.1f} | {r['share of the exposure']} | {r.get('loss per unit of risk')} | {r['t']} |" for r in rows]
        L += ["", "Named (tells apart here, in the falls that set the size and in each half): "
              + (", ".join(f"{f['characteristic']}: {f['group']} (t {f['t']})" for f in oc["named (holds in the falls and each half)"]) or "none")]
    L += ["", "## Levels 2 and 3: the exposure before the costly moves, by kind", "",
          "| | Before the costly moves | Before the opposite moves | Kept | t | Share |", "|---|---|---|---|---|---|"]
    L += [f"| {k} | {v['before the costly moves']} | {v['before the opposite moves']} | {v['kept']} | {v['t']} | "
          f"{v.get('share of the exposure before the costly moves', 1.0)} |" for k, v in ek.items()]
    L += ["", "## Every strategy (ordered by its share of the exposure before the costly moves)", "",
          "| Strategy | Share | Kept | t | Points in the costly moves | Parts (share of its exposure, kept) | Holding period |",
          "|---|---|---|---|---|---|---|"]
    for r in chain[2]["measures"]["every strategy"]:
        parts = "; ".join(f"{p} {v['share of its exposure']}, {v['kept']}" for p, v in r["parts"].items()
                          if v["share of its exposure"] not in (None, 0.0))
        L.append(f"| {r['name']} | {r['share of the exposure before the costly moves']} | {r['kept']} | {r['t']} | "
                 f"{r['points in the costly moves']:+.2f} | {parts} | {r['holding period']} |")
    return "\n".join(L) + "\n"


def run(portfolio, out_dir, root=D.RECORDS):
    import backtest as bt
    import portfolio_book as pb
    x, info = D.frame(portfolio, root)
    B = pb.Book(538.0, portfolio)
    elements = {pb.short(k): {**D.config_elements(B.rows[k]), "id": B.rows[k]["id"]} for k in x.strategy.unique()}
    chain = build(x, elements)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "chain.json").write_text(json.dumps({"info": {k: v for k, v in info.items() if k != "coin_factor"},
                                                    "elements": elements, "chain": chain}, indent=1, default=str) + "\n")
    (out_dir / "chain.md").write_text(markdown(chain, info))
    return chain


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(LIVE))
    a = ap.parse_args(argv)
    chain = run(a.portfolio, STEP / f"{a.campaign}_run")
    for k, lv in enumerate(chain, 1):
        print(f"{k}. {lv['why']} Because {lv['claim']}.")
    return chain


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
