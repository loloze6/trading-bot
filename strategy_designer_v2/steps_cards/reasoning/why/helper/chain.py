"""chain: the why step's measures (card: ../card.md), pure functions on the decisions frame (decisions.py).

Level 1, the portfolio: its result by what the market did (every day, grouped by the market's move against its usual
size); in each group, the result split into the side held (position x the market's move), the coins chosen (position x
the coin's move against the market) and the costs with the trading within the day. The groups that lose are "the
costly moves"; the groups of the other sign, "the opposite moves".
Level 2, each strategy's decision: its position before the costly moves against before the opposite moves (does it tell
them apart?), with the loss it carries there.
Level 3, the decision's parts: the same comparison for each component's signal, the holding period's part and the trade
gate's part; a part as large before both names an element of the config (the component, the holding period).
Never a group chosen by the result: every group is defined by what the market (or the coin) did.

Options (the rounds of WHY_STEP_NIGHT_RUN.md): `by` the groups of levels 2 and 3 ("market": the market's move, the
same groups as level 1; "coin": the coin's own move); `base` the comparison ("opposite": the opposite moves; "all": all
days).
"""
import numpy as np
import pandas as pd

BANDS = (-np.inf, -2.0, -0.5, 0.5, 2.0, np.inf)
NAMES = ("fell hard", "fell", "flat", "rose", "rose hard")
OPPOSITE = {"fell hard": "rose hard", "fell": "rose", "flat": "flat", "rose": "fell", "rose hard": "fell hard"}


def pts(v):
    return round(100 * float(v), 2)


def band(x):
    return pd.cut(x, BANDS, labels=NAMES)


def groups(x, by="market"):
    """The group of every row by what then happened: "market", the market's move of the day against its usual size
    (the side held explains a loss); "relative", the coin's move against the market's, against its usual size (the
    coins chosen explain it); "coin", the coin's own move against its usual size."""
    if "group:" + by in x.columns:                 # fixed once on the whole frame (a part of it keeps the same groups)
        return x["group:" + by]
    if by == "coin":
        return band(x.move_vs_usual)
    if by == "relative":
        rel = x.move - x.market
        return band(rel / rel.abs().median())
    m = x.groupby("day").market.first()
    return x.day.map(band(m / m.abs().median()))


def split(x):
    """The terms of the result: side held, coins chosen, costs and within-day (they add up to the result)."""
    return {"points": pts(x.value.sum()), "side": pts((x.scale * x.pos * x.market).sum()),
            "coins chosen": pts((x.scale * x.pos * (x.move - x.market)).sum()),
            "costs and within-day": pts((x.scale * x.rest).sum())}


def level1(x, days=None, by="market"):
    """The portfolio by what then happened (`groups`, `by`); `days`: only these days (e.g. the falls that set the
    size). The groups that lose are the costly moves; their opposites that do not lose, the opposite moves."""
    g = groups(x, by)
    if days is not None:
        keep = x.day.isin(days)
        x, g = x[keep], g[keep]
    x = x.assign(band=g, expo=x.scale * x.pos)
    rows = []
    for b in NAMES:
        s = x[x.band == b]
        n = int(s.day.nunique())
        rows.append({"market": b, "days": n, **split(s),
                     "net exposure per day": round(float(s.groupby("day").expo.sum().mean()), 4) if n else None,
                     "market move per day %": round(100 * float(s.groupby("day").market.first().mean()), 2) if n else None})
    losing = [r["market"] for r in rows if r["points"] < 0]
    opposite = [OPPOSITE[b] for b in losing if OPPOSITE[b] not in losing]
    return {"by": by, "by_market": rows, "total": {"days": int(x.day.nunique()), **split(x),
                                                   "net exposure per day": round(float(x.groupby("day").expo.sum().mean()), 4)},
            "costly": losing, "opposite": opposite}


TERMS = ("side", "coins chosen", "costs and within-day")
GROUPS_OF = {"side": "market", "coins chosen": "relative"}     # the cases that drive each term


def losing_terms(x, days=None):
    """The portfolio's losing days (or the given days) split into the three terms: which term carries the loss."""
    day = x.groupby("day").value.sum()
    keep = day.index[day < 0] if days is None else days
    return split(x[x.day.isin(keep)])


def compare(v, g, costly, base, days):
    """Mean of v before the costly moves against the base (the opposite moves, or all days), and the t of the
    difference over days (each day one case: the strategy's mean over its coins that day)."""
    a = v[g.isin(costly)].groupby(days[g.isin(costly)]).mean()
    b = v[g.isin(base)].groupby(days[g.isin(base)]).mean() if base != "all" else v.groupby(days).mean()
    if a.empty or b.empty:
        return None, None, None, None
    ma, mb = float(a.mean()), float(b.mean())
    se = float(np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))) if len(a) > 1 and len(b) > 1 else np.nan
    return ma, mb, (ma / mb if abs(mb) > 1e-12 else None), ((ma - mb) / se if se and se > 0 else None)


def level2(x, costly, opposite, by="market", base="opposite"):
    """Each strategy's position before the costly moves against the base."""
    g = groups(x, by)
    ref = opposite if base == "opposite" else "all"
    out = []
    for s, ix in x.groupby("short").groups.items():
        r, gg = x.loc[ix], g[ix]
        ma, mb, ratio, t = compare(r.pos, gg, costly, ref, r.day)
        out.append({"strategy": s, "points": pts(r.value.sum()), "points in the costly moves": pts(r.value[gg.isin(costly)].sum()),
                    "position before the costly moves": None if ma is None else round(ma, 4),
                    "position before the " + ("opposite moves" if base == "opposite" else "average day"): None if mb is None else round(mb, 4),
                    "ratio": None if ratio is None else round(ratio, 2), "t": None if t is None else round(t, 1)})
    return sorted(out, key=lambda r: r["points in the costly moves"])


def level3(x, costly, opposite, by="market", base="opposite"):
    """Each strategy's position split into its parts, each compared as in level 2."""
    g = groups(x, by)
    ref = opposite if base == "opposite" else "all"
    out = []
    for s, ix in x.groupby("short").groups.items():
        r, gg = x.loc[ix], g[ix]
        comps = [c for c in r.columns if c.startswith("c:") and r[c].abs().sum() > 0]
        row = {"strategy": s, "parts": {}}
        for p in comps + ["hold", "gate"]:
            ma, mb, ratio, t = compare(r[p], gg, costly, ref, r.day)
            share = float(r[p][gg.isin(costly)].mean() / r.pos[gg.isin(costly)].mean()) if abs(r.pos[gg.isin(costly)].mean()) > 1e-12 else None
            row["parts"][p[2:] if p.startswith("c:") else p] = {
                "share of the position before the costly moves": None if share is None else round(share, 2),
                "before the costly moves": None if ma is None else round(ma, 4), "base": None if mb is None else round(mb, 4),
                "ratio": None if ratio is None else round(ratio, 2), "t": None if t is None else round(t, 1)}
        out.append(row)
    return out


def parts_of_loss(x, costly, by="market"):
    """The result in the costly moves split exactly by part, strategy by strategy: each component's signal, the
    holding period, the trade gate (scale x part x move), and the costs with the trading within the day (scale x rest).
    They add up to the result there."""
    g = groups(x, by)
    r = x[g.isin(costly)]
    out = []
    for s, t in r.groupby("short"):
        comps = [c for c in t.columns if c.startswith("c:") and t[c].abs().sum() > 0]
        row = {"strategy": s, "points": pts(t.value.sum())}
        for p in comps + ["hold", "gate"]:
            row[p[2:] if p.startswith("c:") else p] = pts((t.scale * t[p] * t.move).sum())
        row["costs and within-day"] = pts((t.scale * t.rest).sum())
        out.append(row)
    return sorted(out, key=lambda r: r["points"])


def tells_apart(t):
    """The workflow's one rule for a measured difference (common/verdicts.md, measures.md: Welch's t, |t| >= 2)."""
    return t is not None and abs(t) >= 2


HALVES = (("2016-2018", "2016-01-01", "2018-12-31"), ("2019-2021", "2019-01-01", "2021-12-31"))   # the explore half's two equal parts


def with_groups(x):
    """The frame with its groups fixed on the whole frame, so that a part of it (one half) keeps the same groups."""
    return x.assign(**{f"group:{b}": groups(x, b) for b in ("market", "relative", "coin")})


def by_half(x, costly, opposite, by, strategy, part="pos"):
    """The comparison of level 2 (part "pos") or 3 (a part) in each half of the explore half."""
    out = {}
    for name, a, b in HALVES:
        r = x[(x.short == strategy) & (x.day >= a) & (x.day <= b)]
        if r.empty:
            out[name] = None
            continue
        ma, mb, ratio, t = compare(r[part], groups(r, by), costly, opposite, r.day)
        out[name] = {"ratio": None if ratio is None else round(ratio, 2), "t": None if t is None else round(t, 1),
                     "points in the costly moves": pts(r.value[groups(r, by).isin(costly)].sum())}
    return out


KINDS = (("signals", "c:"), ("holding periods", "hold"), ("the trade gate", "gate"))


def loss_by_kind(x, costly, by="market", days=None):
    """The portfolio's result in the costly moves (or in `days`) split by kind of part, every strategy together:
    the signals (every component), the holding periods, the trade gate, the costs with the trading within the day.
    They add up to the result there."""
    g = groups(x, by)
    r = x[g.isin(costly)] if days is None else x[g.isin(costly) & x.day.isin(days)]
    comps = [c for c in r.columns if c.startswith("c:")]
    out = {"points": pts(r.value.sum()),
           "signals": pts((r[comps].mul(r.scale * r.move, axis=0)).sum().sum()),
           "holding periods": pts((r.scale * r["hold"] * r.move).sum()),
           "the trade gate": pts((r.scale * r.gate * r.move).sum()),
           "costs and within-day": pts((r.scale * r.rest).sum())}
    return out


def exposure(x, part, costly, opposite, by="market"):
    """A part of the position, in the portfolio's units (scale x part, summed over the coins and strategies of each
    day), before the costly moves against before the opposite moves: means per day, the share kept and Welch's t over
    days. `part`: a column, or a list of columns added together."""
    g = groups(x, by)
    cols = part if isinstance(part, list) else [part]
    v = x[cols].sum(axis=1) * x.scale
    a = v[g.isin(costly)].groupby(x.day[g.isin(costly)]).sum()
    b = v[g.isin(opposite)].groupby(x.day[g.isin(opposite)]).sum()
    ma, mb = float(a.mean()) if len(a) else 0.0, float(b.mean()) if len(b) else 0.0
    se = float(np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))) if len(a) > 1 and len(b) > 1 else np.nan
    return {"before the costly moves": round(ma, 4), "before the opposite moves": round(mb, 4),
            "kept": round(ma / mb, 2) if abs(mb) > 1e-12 else None, "t": round((ma - mb) / se, 1) if se and se > 0 else None}


def exposure_by_kind(x, costly, opposite, by="market"):
    """The portfolio's exposure split by kind of part (signals, holding periods, trade gate: they add up to the
    position), each with its share of the exposure before the costly moves and the share of itself it keeps."""
    comps = [c for c in x.columns if c.startswith("c:")]
    total = exposure(x, "pos", costly, opposite, by)
    out = {"total": total}
    for name, cols in (("signals", comps), ("holding periods", ["hold"]), ("the trade gate", ["gate"])):
        e = exposure(x, cols, costly, opposite, by)
        tc = total["before the costly moves"]
        e["share of the exposure before the costly moves"] = round(e["before the costly moves"] / tc, 2) if abs(tc) > 1e-12 else None
        out[name] = e
    return out


def exposure_by_strategy(x, costly, opposite, by="market"):
    """Every strategy (none left out), ordered by its share of the portfolio's exposure before the costly moves: that
    share, the share it keeps (and t), and its parts (each component, holding period, trade gate) the same way, with
    the points it loses or earns in the costly moves."""
    total = exposure(x, "pos", costly, opposite, by)["before the costly moves"]
    g = groups(x, by)
    out = []
    for s, ix in x.groupby("short").groups.items():
        r = x.loc[ix]
        e = exposure(r, "pos", costly, opposite, by)
        row = {"strategy": s, "share of the exposure before the costly moves":
               round(e["before the costly moves"] / total, 3) if abs(total) > 1e-12 else None,
               "kept": e["kept"], "t": e["t"], "points in the costly moves": pts(r.value[g[ix].isin(costly)].sum()), "parts": {}}
        comps = [c for c in r.columns if c.startswith("c:") and r[c].abs().sum() > 0]
        for p in comps + ["hold", "gate"]:
            ep = exposure(r, p, costly, opposite, by)
            ep["share of its exposure"] = (round(ep["before the costly moves"] / e["before the costly moves"], 2)
                                           if abs(e["before the costly moves"]) > 1e-12 else None)
            row["parts"][p[2:] if p.startswith("c:") else p] = ep
        out.append(row)
    return sorted(out, key=lambda r: -abs(r["share of the exposure before the costly moves"] or 0))


# The loss in the worst falls (2026-12-16: computed once here, read by the need; before, the need recomputed it)
KINDS = {"signals": "signal", "holding periods": "hold", "the trade gate": "gate"}


def term_points(d, col="pos", term="side"):
    """The level-1 term carried by a column of the position (`pos`, or one part: signal, hold, gate), in points:
    the side held = position x the market's move; the coins chosen = position x the coin's move against the market."""
    move = d.market if term == "side" else d.move - d.market
    return 100 * float((d.scale * d[col] * move).sum())


def fall_labels(x):
    """The portfolio's worst falls (the falls that set the size, the why's rule 8), labelled: {day: 'fall k'}."""
    import compare
    return compare.falls_of(x.groupby("day").value.sum().sort_index())


def worst_falls_loss(x, term="side", lab=None):
    """The level-1 term's points on the days of the worst falls, split by kind of part, by strategy and by fall (each
    split adds up to the total). `lab`: the worst falls' days (default: the frame's own; a subset of coins is read on
    the whole portfolio's falls)."""
    lab = fall_labels(x) if lab is None else lab
    d = x[x.day.isin(list(lab))].assign(fall=lambda t: t.day.map(lab))
    by_fall = []
    for f, g in sorted(d.groupby("fall"), key=lambda kv: int(kv[0].split()[1])):
        by_fall.append({"fall": f, "from": str(g.day.min().date()), "to": str(g.day.max().date()), "days": int(g.day.nunique()),
                        "points": round(term_points(g, "pos", term), 1), "portfolio points": round(100 * float(g.value.sum()), 1)})
    return {"points": round(term_points(d, "pos", term), 1), "days": int(d.day.nunique()),
            "by kind": {k: round(term_points(d, c, term), 1) for k, c in KINDS.items()},
            "by strategy": sorted(({"strategy": s, "points": round(term_points(g, "pos", term), 1)} for s, g in d.groupby("short")),
                                  key=lambda r: r["points"]),
            "by fall": by_fall}
