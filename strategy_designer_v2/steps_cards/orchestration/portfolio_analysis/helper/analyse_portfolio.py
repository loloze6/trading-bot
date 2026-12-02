"""portfolio_analysis (card: ../card.md; topic 59): one portfolio version's result taken apart by period, box and
category, the supply beside it, and the next run's direction.

  VENV_PYTHON orchestration/portfolio_analysis/helper/analyse_portfolio.py VERSION     writes portfolio_analysis/<VERSION>/

Reads, under steps_cards/: the version (`orchestration/combine/portfolios/<v>/portfolio.json`), its books' common
records (chart files: the regime from their columns, common/regime.md's contract), the coins' daily files (holding), step 6's rule (`06_profitability/helper/rule.yaml`),
every tested idea's plan, config and verdicts (the supply), the register (the regime map). Writes periods.csv,
contributions.csv.gz, supply.csv, direction.json, analysis.md, and the version's line in INDEX.md.

The definitions: common/period.md (a window, a weak window by step 6's rule read on the window), common/contribution.md
(weight x return / the day's coins, coin-day by coin-day), common/idea_category_record.md (an idea's category),
common/direction.md (need minus supply: the money left).

Why this cannot leak: it reads finished records after the fact; a coin-day's box uses the regime known at the previous
close; no strategy's decision reads it.
"""
import argparse, csv, json, math, sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
FUNC = HERE.parent
STEPS = FUNC.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "06_profitability" / "helper"))
from lib import write_atomic, coin_days, header_fields  # noqa: E402
from regime import REGIMES, regime_name  # noqa: E402
import idea_category as IC  # noqa: E402  (the idea's category, common/idea_category_record.md)
import target_box as TB  # noqa: E402  (the one rule of the direction, common/target_box.md and direction.md)
import boxes as bx  # noqa: E402  (the coin's regime per day, as the box reader reads it)
import combine as cb  # noqa: E402  (the portfolio's daily return, rule 6)
import update as up  # noqa: E402  (holding, the versions, the candidates)
import check_profitability as cp  # noqa: E402  (step 6's Sharpe and Calmar)
import addition as ad  # noqa: E402  (the windows, as `addition` reads them)

RULE = STEPS / "06_profitability" / "helper" / "rule.yaml"
SIDES = ("long", "short")
NO_BOX, NO_POSITION = "no box", "no position at the close"
GROUPS = [f"{p} {s}" for p in REGIMES for s in SIDES] + [NO_BOX, NO_POSITION]
QUESTIONS = ["source_of_return", "horizon", "information", "compared_with", "method", "signal_form"]
FIRST = ["source_of_return", "horizon"]               # the two questions that went with results in B21, read first
def year_of(w):
    """A window's year, a name for a reader (common/period.md): the year its first day is in (research_2016.json)."""
    return {i: y for i, _, _, y in ad.windows()}[w]


def wname(w):
    return f"w{w} ({year_of(w)})"


# --- the version and its books ----------------------------------------------------------------------------------

def version(v, steps=STEPS):
    p = json.loads((steps / "orchestration" / "combine" / "portfolios" / v / "portfolio.json").read_text())
    books = json.loads((cb.REG / "books.json").read_text())
    rows = {r["key"]: r for r in books}
    weights = {b["key"]: b["weight"] for b in p["books"]}
    return p, rows, weights


def category_of(r, steps=STEPS):
    """A book's category: from its run's plan config; for a book rerun in another run (paying_rerun_run), the plan its
    common record names; else the config its backtest record ran (the same config: common_record checks it)."""
    own = steps / "03_test_plan" / r["run"] / "plans" / f"{r['id']}_config.json"
    if own.exists():
        return IC.read_category(own)
    cr = steps / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json"
    plan = json.loads(cr.read_text()).get("plan") if cr.exists() else None
    if plan and (steps / plan).with_name(Path(plan).stem + "_config.json").exists():
        return IC.read_category((steps / plan).with_name(Path(plan).stem + "_config.json"))
    rec = steps / "04_backtest" / r["run"] / "backtests" / r["id"] / "config.json"
    return IC.category(json.loads(rec.read_text()), IC.bar_of(r["id"])) if rec.exists() else {}


# --- contributions (common/contribution.md) -----------------------------------------------------------------------

def record_of(r, steps=STEPS):
    """A book's common record."""
    return steps / "04_backtest" / r["run"] / up.COMMON / "backtests" / r["id"]


def book_coin_days(r, steps=STEPS):
    """A book's common record per coin and day (`record_coin_days`)."""
    return record_coin_days(record_of(r, steps))


def record_coin_days(rec):
    """A backtest record per coin and day: its return (inside a window), the position held at the previous close,
    the window's number; deduplicated as combine reads it."""
    b = coin_days(rec)
    if b is None:
        return None
    b["regime"] = prev_regime(b, rec)
    g = b.groupby(["coin", "window"])
    b["ret"] = g.value.pct_change()
    b["prev_position"] = g.position.shift(1)
    b["w"] = b.window.str[1:].astype(int)
    b = b.dropna(subset=["ret"])
    return b[~b.set_index(["day", "coin"]).index.duplicated()]


def prev_regime(b, record):
    """A book's coin-days (`b`, lib.coin_days of its record) with the coin's regime at the previous day's close (None
    when unknown or when the record holds no previous day): THE ONE PLACE this analysis reads a coin-day's regime, from
    the record's columns (`boxes.day_regimes`; common/regime.md, the regime's contract, rule 3)."""
    at_close = pd.Series(bx.day_regimes(b, record, bx.DATA).to_numpy(), index=pd.MultiIndex.from_arrays([b.coin, b.day]))
    at_close = at_close[~at_close.index.duplicated()]
    prev = pd.MultiIndex.from_arrays([b.coin, b.day - pd.Timedelta(days=1)])
    return pd.Series(at_close.reindex(prev).to_numpy(), index=b.index)


def contributions(weights, rows, steps=STEPS):
    """One row per (book, coin, day): its contribution w x r / N_d, its box group, its window. N_d: the coins with a
    portfolio return that day (combine's per_coin)."""
    return weighted({k: (w, book_coin_days(rows[k], steps)) for k, w in weights.items()})


def weighted(books):
    """The contributions of books given as {key: (weight, record_coin_days)}: a portfolio version's, or one record
    alone (weight 1: a portfolio of that strategy alone, its N_d the coins it has a return on that day)."""
    parts = []
    for k, (w, b) in books.items():
        if b is None:
            continue
        b = b.assign(key=k, weight=w)
        side = np.where(b.prev_position > 1e-9, "long", np.where(b.prev_position < -1e-9, "short", ""))
        b["group"] = np.where(b.regime.isna(), NO_BOX, np.where(side == "", NO_POSITION, b.regime.astype(str) + " " + side))
        b["wr"] = w * b.ret
        parts.append(b[["key", "coin", "day", "w", "group", "wr", "regime"]])
    c = pd.concat(parts, ignore_index=True)
    n = c.groupby("day").coin.nunique()
    c["contribution"] = c.wr / c.day.map(n)
    return c


# --- periods (common/period.md) -----------------------------------------------------------------------------------

def rule_bars(path=RULE):
    r = yaml.safe_load(path.read_text())
    return {"sharpe": r["sharpe_min"], "calmar": r["calmar_min"]}


def periods(daily, hold, bars):
    """One row per window: its result read three ways, step 6's two window checks, weak or not; ranked rows too."""
    out = []
    for w in sorted(daily.w.unique()):
        r = daily[daily.w == w].ret.to_numpy()
        h = hold.reindex(daily[daily.w == w].day).to_numpy()
        h = h[~np.isnan(h)]
        chained = float(np.prod(1 + r) - 1)
        yearly, fall, calmar = cp.calmar_parts(r)
        sh, hs = cp.sharpe(r), cp.sharpe(h)
        ok_s, ok_c = sh > bars["sharpe"], calmar > bars["calmar"]
        w = int(w)
        out.append({"window": w, "year": year_of(w), "days": len(r), "return": chained, "sum": float(r.sum()),
                    "gap": chained - float(r.sum()), "sharpe": sh, "calmar": calmar, "yearly": yearly, "deepest_fall": fall,
                    "holding_return": float(np.prod(1 + h) - 1) if len(h) else None, "holding_sharpe": hs,
                    "sharpe_minus_holding": sh - hs, "sharpe_passes": bool(ok_s), "calmar_passes": bool(ok_c),
                    "weak": not (ok_s and ok_c)})
    stretch, prev = 0, None
    for p in out:
        if p["weak"]:
            stretch += prev is None or not prev["weak"] or prev["window"] != p["window"] - 1
            p["stretch"] = stretch
        else:
            p["stretch"] = ""
        prev = p
    return out


def ranked(rows):
    """The windows from the weakest to the strongest: by the number of step 6's two checks they pass, then Sharpe."""
    return sorted(rows, key=lambda p: (p["sharpe_passes"] + p["calmar_passes"], p["sharpe"], p["window"]))


# --- the supply (common/direction.md) ----------------------------------------------------------------------------

def plan_regime(run, pid, steps=STEPS):
    return TB_book_regime({"run": run, "id": pid}, steps)


def TB_book_regime(r, steps=STEPS):
    sys.path.insert(0, str(steps / "orchestration" / "ideas_similarities_check" / "helper"))
    import ideas_similarities_check as isc
    return isc.book_regime(r, steps)


def tried_ideas(steps=STEPS):
    """Every tested idea (a backtest record and a step 5 verdict, as the census reads them): its run, plan id, verdict,
    the regime its plan names, its side (target_box.idea_side), its category."""
    out = []
    for bt in sorted(steps.glob("04_backtest/*/backtests/*/")):
        run, pid = bt.parent.parent.name, bt.name
        res = steps / "05_verification" / run / "verdicts" / pid / "result.json"
        if not res.exists():
            continue
        try:
            verdict = json.loads(res.read_text()).get("status")
        except ValueError:
            continue
        cfg = steps / "03_test_plan" / run / "plans" / f"{pid}_config.json"
        if verdict is None or not cfg.exists():
            continue
        iid = pid.rsplit("_", 1)[0]
        f = steps / "02_ideation" / run / "ideas" / f"{iid}.md"
        side = TB.idea_side(f.read_text(), run, steps, iid) if f.exists() else None
        out.append({"run": run, "id": pid, "verdict": verdict, "regime": plan_regime(run, pid, steps), "side": side,
                    "category": IC.read_category(cfg)})
    return out


def values(cat, q):
    """The single values a category holds for one question (a strategy of "trend + seasonality" counts in each)."""
    v = (cat or {}).get(q, "")
    return [x for x in v.split(" + ") if x] if q in ("source_of_return", "information", "signal_form") else ([v] if v else [])


def on_side(side, s):
    return side in (s, "both")


def supply(tried, paying, held):
    """For every box and every value of the first two questions: tried, confirmed, paying, in the portfolio, each named
    exactly (the idea's regime is the box's, its side the box's or both)."""
    rows = []
    for p in REGIMES:
        for s in SIDES:
            for q in FIRST:
                for v in (IC.SOURCES + [IC.NO_SOURCE] if q == "source_of_return" else IC.HORIZONS):
                    t = [x for x in tried if x["regime"] == p and on_side(x["side"], s) and v in values(x["category"], q)]
                    pay = [x for x in paying if x["named"] == p and on_side(x.get("side"), s) and v in values(x["category"], q)]
                    rows.append({"box": f"{p} {s}", "question": q, "value": v, "tried": len(t),
                                 "confirmed": sum(1 for x in t if x["verdict"] == "confirmed"), "paying": len(pay),
                                 "in_portfolio": sum(1 for x in pay if x["key"] in held)})
    return rows


# --- the direction (common/direction.md) -------------------------------------------------------------------------

def money(hcd, c, windows):
    """The money by box on the given windows (common/direction.md): need[(regime, side)], what a full position on that
    side made on the portfolio's coin-days in the box (holding's return on each coin-day with a known regime at the
    previous close, divided by the day's coin count as a contribution is, signed by the side); supply[(regime, side)],
    what the portfolio took there (its contributions in the box, every strategy, whatever regime its idea names);
    take[(regime, side)][question][value], the part of the supply taken by the strategies of each kind. In points."""
    n = c.groupby("day").coin.nunique()
    h = hcd[hcd.w.isin(windows) & hcd.regime.notna()]
    held = (100 * h.hold / h.day.map(n)).groupby(h.regime).sum()
    cw = c[c.w.isin(windows)]
    took = (100 * cw.contribution).groupby(cw.group).sum()
    need, sup, take = {}, {}, {}
    for p in REGIMES:
        for s in SIDES:
            need[(p, s)] = (1 if s == "long" else -1) * float(held.get(p, 0.0))
            sup[(p, s)] = float(took.get(f"{p} {s}", 0.0))
            box = cw[cw.group == f"{p} {s}"]
            take[(p, s)] = {q: {v: float(100 * box.contribution[[v in values({q: x}, q) for x in box[q]]].sum())
                                for v in kind_values(q)} for q in FIRST}
    return need, sup, take


def need_by_label(hcd, c, windows):
    """Beside the score, never in it (common/direction.md): each box's need split by the later verdict of the label it
    was read under (common/regime.md, "A label's later verdict"), per element: {box: {element: {verdict: points}}}.
    Held: a specialist of the box could take it; late: only a better reading of the regime, or an idea for the turn."""
    import regime_or_strategy as RS
    n = c.groupby("day").coin.nunique()
    h = hcd[hcd.w.isin(windows) & hcd.regime.notna()]
    pts = 100 * h.hold / h.day.map(n)
    out = {}
    for p in REGIMES:
        for s in SIDES:
            sign = 1 if s == "long" else -1
            m = h.regime == p
            out[f"{p} {s}"] = {el: {v: round(sign * float(pts[m & (h[RS.R.HINDSIGHT[el]] == v)].sum()), 2) + 0.0
                                    for v in RS.R.VERDICTS} for el in RS.ELEMENTS}
    return out


def kind_values(q):
    return IC.SOURCES + [IC.NO_SOURCE] if q == "source_of_return" else IC.HORIZONS


def direction(need, sup, take, need_from, sup_counts):
    """The box by the money (target_box.by_money); inside it, for each first question, score = the box's need minus
    what the portfolio's strategies of that kind took in the box; the values tied at the top (to the hundredth of a
    point) all named, "no source named by the config" never named. No box: no kinds."""
    m = TB.by_money(need, sup)
    out = {"regime": None, "side": None, "kinds": {}, "table": m["table"], "need_from": need_from}
    if m["box"] is None:
        out["none"] = "every box's money left is 0 or less: the portfolio already takes all the money there was"
        return out
    p, s = m["box"]
    out["regime"], out["side"] = p, s
    nb = round(need[(p, s)], 2)
    for q in FIRST:
        counts = {r["value"]: r for r in sup_counts if r["box"] == f"{p} {s}" and r["question"] == q}
        cells = [{"value": v, "took": round(take[(p, s)][q][v], 2), "score": round(nb - round(take[(p, s)][q][v], 2), 2),
                  **{k: counts[v][k] for k in ("tried", "confirmed", "paying", "in_portfolio") if v in counts}}
                 for v in kind_values(q)]
        best = max(x["score"] for x in cells if x["value"] != IC.NO_SOURCE)
        out["kinds"][q] = {"values": [x["value"] for x in cells if x["score"] == best and x["value"] != IC.NO_SOURCE],
                           "score": best, "cells": cells}
    return out


# --- the analysis ------------------------------------------------------------------------------------------------

def holding_by_coin_day(weights, rows, c, wday, weak):
    """Holding, coin-day by coin-day, on the portfolio's coin-days: the coin's return, its regime at the previous close
    (the contributions' own, so need and supply are read on the same box), its window, weak or not."""
    hcd = up.holding_coin_days(weights, rows).rename("hold").reset_index()
    at = c.drop_duplicates(["coin", "day"]).set_index(["coin", "day"])               # every portfolio coin-day has a book
    ix = pd.MultiIndex.from_arrays([hcd.coin, hcd.day])
    hcd["regime"] = at.regime.reindex(ix).to_numpy()
    for col in [x for x in c if x.startswith("hindsight_")]:      # the label's later verdict, the same row's (beside only)
        hcd[col] = at[col].reindex(ix).to_numpy()
    hcd["w"] = hcd.day.map(wday)
    hcd["weak"] = hcd.w.isin(weak)
    return hcd


def analyse(v, steps=STEPS, out_dir=None):
    p, rows, weights = version(v, steps)
    cat = {k: category_of(rows[k], steps) for k in weights}
    c = contributions(weights, rows, steps)
    import regime_or_strategy as RS          # the label's later verdict: read after the fact, beside, never in a rule
    c = RS.with_verdicts(c, {k: record_of(rows[k], steps) for k in weights})
    port_cd, _ = cb.per_coin(weights, rows, up.COMMON)
    port = port_cd.groupby(level="day").mean().dropna()
    hold = up.holding(weights, rows)
    wday = c.groupby("day").w.first()
    daily = pd.DataFrame({"day": port.index, "ret": port.to_numpy(), "w": wday.reindex(port.index).to_numpy()})
    bars = rule_bars()
    per = periods(daily, hold, bars)
    weak = [int(x["window"]) for x in per if x["weak"]]

    # the check of the sums: every grouping adds up to the portfolio's sum of daily returns
    check = {"portfolio_sum": float(port.sum()), "contributions_sum": float(c.contribution.sum()),
             "difference": float(c.contribution.sum() - port.sum()), "days": int(len(port)), "coin_days": int(len(port_cd)),
             "chained": float(np.prod(1 + port.to_numpy()) - 1)}
    check["gap"] = check["chained"] - check["portfolio_sum"]
    st = cb.stats(port)
    check["sharpe"], check["yearly"] = st["sharpe"], st["yearly"]

    for q in QUESTIONS:
        c[q] = c.key.map(lambda k: cat[k].get(q, "") or "none")
    c["weak"] = c.w.isin(weak)
    contrib = c.groupby(["w", "key", "group", "source_of_return", "horizon"], as_index=False).agg(
        contribution=("contribution", "sum"), coin_days=("contribution", "size"))

    # the supply and the direction
    strategies = TB.map_strategies(steps)
    for s in strategies:
        s["category"] = category_of(s, steps)
    tried = tried_ideas(steps)
    sup = supply(tried, strategies, set(weights))
    hcd = holding_by_coin_day(weights, rows, c, wday, weak)
    every_window = sorted(int(w) for w in c.w.unique())
    d = direction(*money(hcd, c, weak or every_window), {"version": v, "weak_windows": weak, "read_on":
                  "the weak windows" if weak else "every window (no window is weak)"}, sup)
    d["need_by_label"] = need_by_label(hcd, c, weak or every_window)
    every = direction(*money(hcd, c, every_window), {"version": v, "read_on": "every window"}, sup) if weak else None
    rs = RS.boxed(c)
    rs_split = pd.concat([RS.split(rs, el, ("w", "group")) for el in RS.ELEMENTS], ignore_index=True)
    res = {"version": v, "periods": per, "holding_coin_days": hcd, "check": check, "contributions": contrib, "c": c, "supply": sup, "direction": d,
           "every_window": every, "categories": cat, "weights": weights, "bars": bars, "tried": len(tried),
           "tried_no_regime": sum(1 for x in tried if not x["regime"]),
           "tried_no_side": sum(1 for x in tried if x["regime"] and not x["side"]), "hold": hold,
           "port_cd": port_cd, "rs_split": rs_split}
    if out_dir is not False:
        write(res, out_dir or FUNC / v)
    return res


def pct(x):
    return "" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:+.1f} %"


def num(x):
    return "inf" if x == math.inf else f"{x:.2f}"


def short(k):
    return k.split("__", 1)[1][:60]


def write(res, d):
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    per, c, check = res["periods"], res["c"], res["check"]
    with open(d / "periods.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(per[0]), lineterminator="\n")
        w.writeheader()
        w.writerows([{k: (round(v, 6) if isinstance(v, float) and v != math.inf else v) for k, v in r.items()} for r in per])
    res["contributions"].round({"contribution": 8}).to_csv(d / "contributions.csv.gz", index=False, lineterminator="\n",
                                                           compression={"method": "gzip", "mtime": 0})   # the same bytes each time
    with open(d / "supply.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res["supply"][0]), lineterminator="\n")
        w.writeheader()
        w.writerows(res["supply"])
    rs = res["rs_split"]
    rs[rs.coin_days > 0].round({"net": 4, "se": 4}).to_csv(d / "regime_or_strategy.csv", index=False, lineterminator="\n")
    dj = {k: res["direction"][k] for k in ("regime", "side", "none", "kinds", "need_from", "table", "need_by_label")
          if k in res["direction"]}
    if res["every_window"]:
        dj["with_every_window"] = {"regime": res["every_window"]["regime"], "side": res["every_window"]["side"]}
    write_atomic(d / "direction.json", json.dumps(dj, indent=1, default=int) + "\n")
    write_atomic(d / "analysis.md", text(res))
    if d.resolve() != (FUNC / res["version"]).resolve():        # a scratch folder (a proof): the index is left alone
        return
    idx = FUNC / "INDEX.md"
    lines = [l for l in (idx.read_text().splitlines() if idx.exists() else
                         ["# The portfolio's analyses (card.md): one line per version", ""]) if not l.startswith(f"| {res['version']} |")]
    if not any(l.startswith("| Version |") for l in lines):
        lines += ["| Version | Weak windows (step 6's Sharpe and Calmar on the window) | Direction | Sum of daily returns | Compounding gap |", "|---|---|---|---|---|"]
    weak = [p for p in per if p["weak"]]
    dr = res["direction"]
    lines.append(f"| {res['version']} | {', '.join(wname(p['window']) for p in weak) or 'none'} | {box_or_none(dr)} "
                 f"| {pct(check['portfolio_sum'])} | {pct(check['gap'])} |")
    write_atomic(idx, "\n".join(lines) + "\n")


def box_or_none(d):
    return f"{d['regime']}, {d['side']}" if d["regime"] else "none"


def direction_text(d, every):
    """The direction's part of analysis.md: the box (or none), its reason, the kinds inside it, the twelve boxes."""
    wins = ", ".join(f"w{w}" for w in d["need_from"].get("weak_windows", [])) or "all"
    out = []
    if d["regime"]:
        t = d["table"][0]
        out += [f"**{box_or_none(d)}**: the box with the most money left in {d['need_from']['read_on']} ({wins}): a full "
                f"{d['side']} position on the portfolio's coin-days there made {t['need']:+.2f} points, the portfolio took "
                f"{t['supply']:+.2f}, {t['score']:+.2f} left. Inside it, the kinds of idea whose strategies took the least "
                "there (score = the box's need minus what the strategies of that kind took; ties all named):", ""]
        for q, k in d["kinds"].items():
            out += [f"- {q.replace('_', ' ')}: {', '.join(k['values'])} (score {k['score']:+.2f})"]
        for q, k in d["kinds"].items():
            out += ["", f"**{q.replace('_', ' ')} in the box: took (points) / score; tried / confirmed / paying / in the portfolio**", ""]
            out += table(["Value", "Took", "Score", "Tried / confirmed / paying / in the portfolio"],
                         [[x["value"], f"{x['took']:+.2f}", f"{x['score']:+.2f}",
                           f"{x.get('tried', '')}/{x.get('confirmed', '')}/{x.get('paying', '')}/{x.get('in_portfolio', '')}"]
                          for x in k["cells"]])
    else:
        out += [f"**No box recommended** in {d['need_from']['read_on']} ({wins}): {d['none']}."]
    if every:
        out += ["", f"With every window counted (the same rule): {box_or_none(every)}."]
    out += ["", "The ranked list behind it (need: a full position on the box's side, on the portfolio's coin-days in the "
            "box, as a contribution is counted; supply: the portfolio's contributions in the box, every strategy; points):",
            "", TB.money_table_md(d["table"])]
    if d.get("need_by_label"):
        out += ["", "Beside the score, never in it: each box's need split by the later verdict of the label it was read "
                "under (`common/regime.md`, \"A label's later verdict\"): held, a specialist of the box could take it; "
                "late, only a better reading of the regime or an idea for the turn could. The box's label (both elements), "
                "then the trend element alone; points; undetermined: the last days of the data.", ""]
        nb = d["need_by_label"]
        out += table(["Box", "Need", "Label held", "Label late", "Undetermined", "Trend held", "Trend late"],
                     [[f"{r['regime']}, {r['side']}", f"{r['need']:+.2f}"]
                      + [f"{nb[r['regime'] + ' ' + r['side']]['regime'][v]:+.2f}" for v in ("held", "late", "undetermined")]
                      + [f"{nb[r['regime'] + ' ' + r['side']]['trend'][v]:+.2f}" for v in ("held", "late")]
                      for r in d["table"]])
    return out


def regime_or_strategy_text(res):
    """Part 7: every boxed result split by whether its label held or was late (regime_or_strategy.py), by box, over
    every window and the weak ones."""
    import regime_or_strategy as RS
    c = RS.boxed(res["c"])
    weak = [p["window"] for p in res["periods"] if p["weak"]]
    out = ["## 7. Regime or strategy (`common/regime.md`, \"A label's later verdict\"; `helper/regime_or_strategy.py`)", "",
           "Each box's contribution split by the later verdict of the coin's label at the previous close: late (the "
           "regime's part: the coin was not in the regime the label said), held (the strategy's part); net in points "
           "± one standard error by day (a floor). A part loses when its net is under minus two standard errors. "
           "Read after the fact only: no rule of this analysis reads it. `regime_or_strategy.csv`: by window and box.", ""]
    for title, sub in (("every window", c), ("the weak windows", c[c.w.isin(weak)])):
        if sub.empty:
            continue
        out += [f"**By box, {title}** (late / held; coin-days late / held)", ""]
        rows = []
        for g in GROUPS[:-2]:
            x = sub[sub.group == g]
            if x.empty:
                continue
            cells = []
            for el in RS.ELEMENTS:
                p = RS.parts(x, el)
                cells.append(f"{p['late']['net']:+.1f} ± {p['late']['se']:.1f} / {p['held']['net']:+.1f} ± {p['held']['se']:.1f}")
            p = RS.parts(x, "regime")
            rows.append([g, f"{100 * x.contribution.sum():+.1f}"] + cells + [f"{p['late']['coin_days']} / {p['held']['coin_days']}",
                                                                              RS.reading(p)])
        out += table(["Box", "Net", "Trend: late / held", "Agitation: late / held", "Both (the box's label): late / held",
                      "Coin-days (both)", "The loss (both)"], rows) + [""]
    return out


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]


def crossing(c, rowkey, colkey, rows_order, cols_order, n_coin_days):
    """A crossing: each cell the contribution (points), the strategies with a contribution, the share of the portfolio's
    coin-days on which one of them held a position at the previous close there."""
    g = c.groupby([rowkey, colkey]).agg(contribution=("contribution", "sum"), strategies=("key", "nunique"))
    held = c[c.group != NO_POSITION]
    g["coin_days"] = held.assign(cd=list(zip(held.coin, held.day))).groupby([rowkey, colkey]).cd.nunique()
    g["coin_days"] = g.coin_days.fillna(0)
    out = []
    for r in rows_order:
        cells = []
        for k in cols_order:
            if (r, k) in g.index:
                x = g.loc[(r, k)]
                cells.append(f"{100 * x.contribution:+.1f} ({int(x.strategies)}; {100 * x.coin_days / n_coin_days:.0f} %)")
            else:
                cells.append("")
        out.append([r] + cells)
    return table([""] + list(cols_order), out)


def text(res):
    per, c, check, d = res["periods"], res["c"], res["check"], res["direction"]
    n = check["coin_days"]
    weak = [p for p in per if p["weak"]]
    out = [f"# The portfolio's analysis: {res['version']} (`orchestration/portfolio_analysis/card.md`)", "",
           f"{len(res['weights'])} strategies; {check['days']} days, {check['coin_days']} coin-days of the portfolio "
           f"({len(c)} strategy-coin-days). Contributions are sums of daily returns, in points (`common/contribution.md`): "
           f"they add up to the portfolio's sum of daily returns, {pct(check['portfolio_sum'])} "
           f"(difference {check['difference']:.1e}); chained, the daily returns give {pct(check['chained'])}: the "
           f"compounding gap is {pct(check['gap'])}. Sharpe {check['sharpe']}, yearly {pct(check['yearly'])}.", "",
           "## 1. By period (`common/period.md`)", "",
           f"A weak window fails step 6's rule read on the window: Sharpe above {res['bars']['sharpe']} and Calmar "
           f"above {res['bars']['calmar']} (`06_profitability/helper/rule.yaml`). Step 6's other checks (one window left "
           "out, trades per day) need several windows or the trades: they do not apply to one window. Holding, the "
           "return and the deepest fall are shown, not ruled.", "",
           f"**Weak windows: {len(weak)} of {len(per)}:** "
           + (", ".join(wname(p["window"]) for p in weak) or "none")
           + f"; stretches: {max([p['stretch'] for p in weak] or [0])}.", "",
           "Ranked from the weakest to the strongest (the number of the two checks passed, then Sharpe):", ""]
    out += table(["Rank", "Window", "Weak", "Sharpe", "Calmar", "Return", "Sum", "Holding", "Sharpe - holding's", "Deepest fall", "Days"],
                 [[i, wname(p["window"]), "weak" if p["weak"] else "", num(p["sharpe"]), num(p["calmar"]), pct(p["return"]),
                   pct(p["sum"]), pct(p["holding_return"]), num(p["sharpe_minus_holding"]), pct(p["deepest_fall"]), p["days"]]
                  for i, p in enumerate(ranked(per), 1)])
    out += ["", "By year (names only: windows grouped under their year; no rule reads a year):", ""]
    yrs = sorted({p["year"] for p in per})
    out += table(["Year", "Windows", "Weak", "Sum of daily returns"],
                 [[y, ", ".join(f"w{p['window']}" for p in per if p["year"] == y),
                   ", ".join(f"w{p['window']}" for p in per if p["year"] == y and p["weak"]) or "",
                   pct(sum(p["sum"] for p in per if p["year"] == y))] for y in yrs])

    period = c.weak.map({True: "weak windows", False: "the other windows"})
    c = c.assign(period=period)
    hold = res["hold"]
    out += ["", "## 2. By box (the coin's regime at the previous close, the side of the position held then)", "",
            "Each cell: the contribution in points (the strategies with a contribution; the share of the portfolio's coin-days on which one of them held a position at the previous close, in the cell: a coin-day can be in several cells, one per strategy; 0 % for \"no position at the close\").", ""]
    out += crossing(c.assign(all="every window"), "group", "all", GROUPS, ["every window"], n)
    h = res["holding_coin_days"]
    out += ["", "Holding by the coin's regime at the previous close (the market's own move there: was there money to "
            "take?): the mean of the coins' daily returns on the portfolio's coin-days, in bps a day (the coin-days).", ""]
    hr = lambda m: f"{1e4 * m.hold.mean():+.1f} ({len(m)})" if len(m) else ""
    out += table(["Regime", "Weak windows", "The other windows"],
                 [[p, hr(h[(h.regime == p) & h.weak]), hr(h[(h.regime == p) & ~h.weak])] for p in REGIMES]
                 + [["unknown", hr(h[h.regime.isna() & h.weak]), hr(h[h.regime.isna() & ~h.weak])]])
    out += ["", "## 3. By category (`common/idea_category.md`), the two questions that went with results first", ""]
    for q in QUESTIONS:
        vals = sorted(c[q].unique())
        out += [f"**{q.replace('_', ' ')}**", ""] + crossing(c.assign(all="every window"), q, "all", vals, ["every window"], n) + [""]
    out += ["## 4. The crossings", "", "### Weak windows against the other windows, by box (read first: every coin-day has a box)", ""]
    out += crossing(c, "group", "period", GROUPS, ["weak windows", "the other windows"], n)
    for q in FIRST:
        out += ["", f"### Box x {q.replace('_', ' ')}, every window", ""]
        out += crossing(c, "group", q, GROUPS, sorted(c[q].unique()), n)
        out += ["", f"### Box x {q.replace('_', ' ')}, the weak windows only", ""]
        out += crossing(c[c.weak], "group", q, GROUPS, sorted(c[q].unique()), n)
    wins = [f"w{w}" for w in sorted(c.w.unique())]
    cw = c.assign(wn="w" + c.w.astype(str))
    out += ["", "### Window x box (every window, for the stretch's shape)", ""]
    out += crossing(cw, "wn", "group", wins, [g for g in GROUPS if g in set(c.group)], n)
    for q in FIRST:
        out += ["", f"### Window x {q.replace('_', ' ')}", ""]
        out += crossing(cw, "wn", q, wins, sorted(c[q].unique()), n)

    out += ["", "## 5. The supply beside the need (`supply.csv`)", "",
            f"Named exactly: the idea's plan names the box's regime and its side is the box's (or both), as the target "
            f"box counts. Tried: {res['tried']} ideas with a step 5 verdict and a config; paying: the regime map's "
            "strategies (step 5 confirmed, step 6 profitable enough); in the portfolio: this version's. An empty cell "
            "(tried 0) is told apart from a cell tried and failed (tried, paying 0). "
            f"Not placed in a box: {res['tried_no_regime']} tried ideas whose plan names no regime (they act in every "
            f"regime) and {res['tried_no_side']} whose side is not known (`target_box.md`, the idea's side).", ""]
    sup = res["supply"]
    for q in FIRST:
        vals = [v for v in (IC.SOURCES + [IC.NO_SOURCE] if q == "source_of_return" else IC.HORIZONS)]
        out += [f"**Box x {q.replace('_', ' ')}: tried / confirmed / paying / in the portfolio**", ""]
        out += table(["Box"] + vals, [[b] + [next(f"{r['tried']}/{r['confirmed']}/{r['paying']}/{r['in_portfolio']}"
                                                  for r in sup if r["box"] == b and r["question"] == q and r["value"] == v)
                                             for v in vals] for b in GROUPS[:-2]]) + [""]

    out += ["## 6. The direction (`common/direction.md`)", ""] + direction_text(d, res["every_window"])
    out += [""] + regime_or_strategy_text(res)
    return "\n".join(out) + "\n"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("version")
    a.add_argument("--out", help="write the analysis there instead of portfolio_analysis/<version>/ (a proof); "
                                 "INDEX.md is then left alone")
    args = a.parse_args()
    res = analyse(args.version, out_dir=args.out)
    print(f"{args.version}: weak windows {[p['window'] for p in res['periods'] if p['weak']]}; direction "
          f"{box_or_none(res['direction'])}; sums {res['check']}")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
