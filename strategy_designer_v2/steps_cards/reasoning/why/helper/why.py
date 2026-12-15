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

LIVE = D.ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
SIDE = {True: "long", False: "short"}
MOVE = {"fell hard": "falls hard", "fell": "falls", "rose": "rises", "rose hard": "rises hard", "flat": "is flat"}


def falls_days(x):
    """The days of the falls that set the size: the 5 deepest falls of the frame's daily series (the need step's
    falls, `compare.falls_of`)."""
    import compare
    falls = compare.falls_of(x.groupby("day").value.sum().sort_index())
    return [d for d, f in falls.items() if f != "outside"]


def majority(items, total):
    """The fewest items, largest loss first, that carry more than half of the loss (one rule wherever the chain
    names who or what carries a loss: the rest stays in the measures, visible)."""
    out, acc = [], 0.0
    for k, v in sorted(items, key=lambda kv: kv[1]):
        out.append((k, v))
        acc += v
        if acc < 0.5 * total:            # losses are negative: more than half of the loss reached
            break
    return out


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


def build(x, elements):
    """The chain: the measures of each level and its why / because sentence. One rule for every portfolio: level 1
    names the term that carries the loss (side held, coins chosen, costs); its cases (the market's moves for the side,
    the coins' moves against the market for the coins chosen) are the groups of levels 2 and 3."""
    x = C.with_groups(x)
    fdays = falls_days(x)
    terms_l, terms_f = C.losing_terms(x), C.losing_terms(x, fdays)
    lost = [(k, terms_l[k]) for k in C.TERMS if terms_l[k] < 0]
    term = majority(lost, sum(v for _, v in lost))[0][0] if lost else None
    head = (f"on its {int((x.groupby('day').value.sum() < 0).sum())} losing days it loses {-terms_l['points']:.1f} points: "
            + ", ".join(f"{k} {terms_l[k]:+.1f}" for k in C.TERMS)
            + f"; in the falls that set the size, {-terms_f['points']:.1f} points: " + ", ".join(f"{k} {terms_f[k]:+.1f}" for k in C.TERMS))
    if term not in C.GROUPS_OF:
        return [{"why": "Why does the portfolio lose money?", "because": f"of its {term}: {head}", "measures": {"losing days": terms_l,
                 "the falls that set the size": terms_f}, "stop": f"{term}: not measured further yet (hypothesis)"}]
    by = C.GROUPS_OF[term]
    l1, f1 = C.level1(x, by=by), C.level1(x, fdays, by=by)
    costly, opposite = l1["costly"], l1["opposite"]
    cdays = sum(r["days"] for r in l1["by_market"] if r["market"] in costly)
    e_c, e_o = net(l1["by_market"], costly), net(l1["by_market"], opposite)
    held = SIDE[e_c > 0]
    what = {"market": "the market", "relative": "its coins against the market"}[by]
    moves = " or ".join(MOVE[b] for b in costly)
    lost_c = sum(r["points"] for r in l1["by_market"] if r["market"] in costly)
    term_c = sum(r[term] for r in l1["by_market"] if r["market"] in costly)
    because1 = (f"it is {held} when {what} {moves}: the {term} loses {-term_c:.1f} points on those {cdays} days "
                f"(all terms {lost_c:+.1f}); " + head)
    l2 = C.level2(x, costly, opposite, by, "opposite")
    keep = e_c / e_o if e_o else None
    carriers = [r for r in l2 if r["points in the costly moves"] < 0]
    top = [r for r, _ in majority([(r, r["points in the costly moves"]) for r in carriers],
                                  sum(r["points in the costly moves"] for r in carriers))]
    def halves(s, part):
        h = C.by_half(x, costly, opposite, by, s, part)
        same = [k for k, v in h.items() if v and v["ratio"] is not None]
        words = "; ".join(f"{k}: keeps {v['ratio']:.2f}, t {v['t']:+.1f}" for k, v in h.items() if v and v["ratio"] is not None)
        return h, f" [by half: {words}]" if same else ""
    for r in top:
        r["by half"], r["_h"] = halves(r["strategy"], "pos")
    because2 = (f"its strategies keep {keep:.0%} of their {held} exposure before those moves (net exposure {e_c:.3f} against "
                f"{e_o:.3f} before the opposite moves); the strategies carrying more than half of the loss there: "
                + "; ".join(f"{name(r['strategy'], elements)}, {-r['points in the costly moves']:.1f} points, "
                            f"{verdict(r['ratio'], r['t'])}{r.pop('_h')}" for r in top))
    l3 = C.level3(x, costly, opposite, by, "opposite")
    split = C.parts_of_loss(x, costly, by)
    kinds = C.loss_by_kind(x, costly, by)
    kinds_f = C.loss_by_kind(x, costly, by, fdays)
    kinds_h = {n: C.loss_by_kind(x[(x.day >= a) & (x.day <= b)], costly, by) for n, a, b in C.HALVES}
    order = [k for k, _ in majority([(k, kinds[k]) for k in ("signals", "holding periods", "the trade gate", "costs and within-day")
                                     if kinds[k] < 0], sum(kinds[k] for k in ("signals", "holding periods", "the trade gate",
                                                                               "costs and within-day") if kinds[k] < 0))]
    head3 = (f"of the {-kinds['points']:.1f} points lost in those moves, " + ", ".join(
        f"{k} {'carries' if k == 'the trade gate' else 'carry'} {-kinds[k]:.1f}" if kinds[k] < 0
        else f"{k} {'adds' if k == 'the trade gate' else 'add'} {kinds[k]:.1f}" for k in
        ("signals", "holding periods", "the trade gate", "costs and within-day"))
        + f" (2016-2018: signals {kinds_h['2016-2018']['signals']:+.1f}, holding {kinds_h['2016-2018']['holding periods']:+.1f}; "
        f"2019-2021: signals {kinds_h['2019-2021']['signals']:+.1f}, holding {kinds_h['2019-2021']['holding periods']:+.1f}; "
        f"in the falls that set the size: signals {kinds_f['signals']:+.1f}, holding {kinds_f['holding periods']:+.1f})")
    pieces = []
    for r in top:
        s = r["strategy"]
        el = elements.get(s, {})
        sp = next(p for p in split if p["strategy"] == s)
        pr = next(p for p in l3 if p["strategy"] == s)["parts"]
        named = [kv for kv in sorted(((k, v) for k, v in sp.items() if k not in ("strategy", "points")), key=lambda kv: kv[1])
                 if kv[1] < 0]
        for k, v in majority(named, sp["points"]):
            if k == "costs and within-day":
                pieces.append(f"{s}: its costs and trading within the day carry {-v:.1f} of its {-sp['points']:.1f} points")
                continue
            m = pr.get(k, {})
            if k == "hold":
                part = f"its holding period ({el.get('holding_bars')} bars of {el.get('bar')})"
            elif k == "gate":
                part = "the trade gate (a change too small to trade)"
            else:
                c = el.get("components", {}).get(k, {})
                part = (f"its component {k} ({c.get('class')}: " + ", ".join(f"{a} {b}" for a, b in c.get("params", {}).items())
                        + f"; acts in {c.get('acts in')})")
            h, hw = halves(s, k if k in ("hold", "gate") else "c:" + k)
            m["by half"] = h
            pieces.append(f"{s}: {part} carries {-v:.1f} of its {-sp['points']:.1f} points and {verdict(m.get('ratio'), m.get('t'))}{hw}")
    # the short sentences: what the operator reads first (the long ones and the measures follow)
    short1 = (f"it is {held} when {what} {moves}: the {term} loses {-term_c:.0f} points on those {cdays} days "
              f"({'the same' if terms_f[term] < 0 else 'not the same'} in the falls that set the size: {term} {terms_f[term]:+.0f})")
    short2 = (f"its strategies keep {keep:.0%} of their {held} exposure before those moves; "
              + " and ".join(name(r['strategy'], elements) for r in top) + " carry more than half of the loss there")
    small = []
    for r in top:
        s, el = r["strategy"], elements.get(r["strategy"], {})
        sp = next(p for p in split if p["strategy"] == s)
        k, v = min(((k, v) for k, v in sp.items() if k not in ("strategy", "points")), key=lambda kv: kv[1])
        m = next(p for p in l3 if p["strategy"] == s)["parts"].get(k, {})
        what3 = (f"its {el.get('holding_bars')}-bar holding period ({el.get('bar')})" if k == "hold" else "its trade gate" if k == "gate"
                 else f"its {k} signal ({el.get('components', {}).get(k, {}).get('class', '')})")
        hh = C.by_half(x, costly, opposite, by, s, k if k in ("hold", "gate") else "c:" + k)
        small.append(f"{s}: {what3} keeps {m.get('ratio')} of its bet before them"
                     + " (" + ", ".join(f"{n} {h['ratio']}" for n, h in hh.items() if h and h.get("ratio") is not None) + ")")
    short3 = (f"holding periods carry {-kinds['holding periods']:.0f} of the {-kinds['points']:.0f} points lost there and signals "
              f"{-kinds['signals']:.0f}; " + "; ".join(small))
    chain = [
        {"why": "Why does the portfolio lose money?", "short": short1, "because": because1, "term": term, "groups": by,
         "measures": {"losing days": terms_l, "the falls that set the size": terms_f, "by what happened": l1,
                      "by what happened, in the falls that set the size": f1}},
        {"why": f"Why is it {held} when {what} {moves}?", "short": short2, "because": because2, "measures": l2},
        {"why": f"Why do {', '.join(name(r['strategy'], elements) for r in top)} keep their position before those moves?",
         "short": short3, "because": head3 + ". Strategy by strategy: " + "; ".join(pieces),
         "measures": {"parts": l3, "loss by part": split, "loss by kind": kinds, "loss by kind, by half": kinds_h,
                      "loss by kind, in the falls that set the size": kinds_f, "kinds carrying more than half": order},
         "stop": "names elements of the config (a component, the holding period, the trade gate)"},
    ]
    return chain


def markdown(chain, info):
    L = [f"# Why, {info['portfolio']} (explore half, {info['days']} days, {len(info['coins'])} coins)", "",
         "## The chain, short", ""]
    L += [f"{k}. **{lv['why']}** Because {lv.get('short', lv['because'])}." for k, lv in enumerate(chain, 1)]
    L += ["", "## The chain, with its counts", ""]
    for k, lv in enumerate(chain, 1):
        L += [f"## Level {k}", "", f"**{lv['why']}** Because {lv['because']}.", ""]
        if lv.get("stop"):
            L += [f"Stop: {lv['stop']}.", ""]
    l1 = chain[0]["measures"]["by what happened"]
    L += ["## Measures", "", "### Level 1: the portfolio by what the market did (points)", "",
          "| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['market']} | {r['days']} | {r['points']:+.2f} | {r['side']:+.2f} | {r['coins chosen']:+.2f} | {r['costs and within-day']:+.2f} | {r['net exposure per day']} |"
          for r in l1["by_market"]]
    f1 = chain[0]["measures"]["by what happened, in the falls that set the size"]
    L += ["", "In the falls that set the size:", "", "| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['market']} | {r['days']} | {r['points']:+.2f} | {r['side']:+.2f} | {r['coins chosen']:+.2f} | {r['costs and within-day']:+.2f} | {r['net exposure per day']} |"
          for r in f1["by_market"]]
    L += ["", "### Level 2: each strategy before the costly moves against before the opposite moves", "",
          "| Strategy | Points, all days | Points, costly moves | Position before costly | Position before opposite | Ratio | t |", "|---|---|---|---|---|---|---|"]
    for r in chain[1]["measures"]:
        L.append(f"| {r['strategy']} | {r['points']:+.2f} | {r['points in the costly moves']:+.2f} | {r['position before the costly moves']} | "
                 f"{r['position before the opposite moves']} | {r['ratio']} | {r['t']} |")
    L += ["", "### Level 3: the loss in the costly moves by part (points)", ""]
    for r in chain[2]["measures"]["loss by part"]:
        L.append(f"- {r['strategy']}: " + ", ".join(f"{k} {v:+.2f}" for k, v in r.items() if k != "strategy"))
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
        print(f"{k}. {lv['why']} Because {lv.get('short', lv['because'])}.")
    return chain


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
