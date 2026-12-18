"""combine (card: ../card.md): one portfolio version from the register's books, by the card's rules 1 to 6.

  VENV_PYTHON orchestration/combine/helper/combine.py --version NAME

Reads each paying book's boxes by the box reader (boxes.table, unrounded; `../boxes.csv` is its rounded view), the register (books.json, the books' daily returns) and each book's record. Writes
`../portfolios/<version>/`: portfolio.json (the books, their boxes and weights), measures.json (in-sample, against
alternative (a) and P4's 20 strategies), and a line in `../portfolios/INDEX.md`. The unseen coins are judged later
(next steps 1u), on the same version.
Why this cannot leak: it reads finished records after the fact; no rule reads a result beyond step 6's answer, step
5's answer on the common record and the sign of a book's return in each of its boxes.
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FUNC = HERE.parent
STEPS = FUNC.parents[1]
REG = STEPS / "orchestration" / "ideas_similarities_check" / "register"
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(STEPS / "common"))
import boxes as bx  # noqa: E402
from lib import write_atomic, utc_now  # noqa: E402

RELATED = 0.6                  # rule 4: correlation in size at or above it, on the days of the shared boxes: the same
                               # bet. PROVISIONAL (operator, 2026-12-01): to be confirmed on the unseen coins before it is
                               # fixed; if it does not hold there, 0.5 stays (the card, rule 4)
LOSING_T = -2.0               # rule 2 (topic 63, the operator 2026-12-06): a box is losing when its return is shown
                              # negative, t at or below -2: step 5's level of evidence, no new number
MIN_DAYS = 365                 # under a year of days of the shared boxes in common: not comparable (common/measures.md)


def coin_day_regimes(r, records="", data=None):
    """A book's return and regime on each of its coin-days, on a record (its research record, or with records="common"
    its common record): the return from the previous close to the day's close, the regime at the day's close (read
    from the record's columns, boxes.day_regimes: the one reader); None when it has no record."""
    rec = STEPS / "04_backtest" / r["run"] / records / "backtests" / r["id"]
    b = bx.coin_days(rec)
    if b is None:
        return None
    b["regime"] = bx.day_regimes(b, rec, bx.DATA if data is None else data)
    b["ret"] = b.groupby(["coin", "window"]).value.pct_change()
    b = b.dropna(subset=["ret"])
    b = b[~b.set_index(["day", "coin"]).index.duplicated()]
    return b.set_index(["day", "coin"])[["ret", "regime"]]


def shared_days_correlation(a, b, regimes):
    """Rule 4's measure (common/regime.md, "the days of a shared box"): two books' coin-days (coin_day_regimes) kept
    where the coin's regime is one of `regimes` (the regimes of the boxes both are placed in); each book's daily return
    is the mean over its coins kept that day; (the days both have, the correlation in size of the two series on them)."""
    d = [f[f.regime.isin(set(regimes))].ret.groupby(level="day").mean() for f in (a, b)]
    j = pd.concat(d, axis=1, join="inner").dropna()
    return len(j), (abs(j.corr().iloc[0, 1]) if len(j) > 2 else np.nan)


def correlation_on(rows, records="", data=None):
    """Rule 4's measure on a record (each book read once, each pair once): corr(a, b, regimes) = (the days both have
    on the days of `regimes`, the correlation in size on them; (0, nan) when a book has no record)."""
    seen, pairs = {}, {}

    def of(k):
        if k not in seen:
            seen[k] = coin_day_regimes(rows[k], records, data)
        return seen[k]

    def corr(a, b, regimes):
        key = (min(a, b), max(a, b), frozenset(regimes))
        if key not in pairs:
            fa, fb = of(a), of(b)
            pairs[key] = (0, np.nan) if fa is None or fb is None else shared_days_correlation(fa, fb, regimes)
        return pairs[key]
    return corr


def related_on(rows, records="", data=None, corr=None):
    """Rule 4: whether two books are the same bet (common/distinct_bets.md), on the days of the boxes they share, on a
    record: at least MIN_DAYS such days in common and a correlation in size at or above RELATED. `corr`: a
    correlation_on already made (the same pairs read once)."""
    corr = correlation_on(rows, records, data) if corr is None else corr

    def related(a, b, regimes):
        n, c = corr(a, b, regimes)
        return bool(n >= MIN_DAYS and c >= RELATED)
    related.corr = corr
    return related


def same_bet_graph(keys, boxes, corr):
    """Between the books `keys` (in that order): C, the correlation in size of each pair compared (a box shared, at
    least MIN_DAYS days of the shared boxes); R, the pairs that are the same bet (C at or above RELATED); compared."""
    n = len(keys); C = np.zeros((n, n)); compared = np.zeros((n, n), bool)
    for i in range(n):
        for j in range(i + 1, n):
            shared = set(boxes[keys[i]]) & set(boxes[keys[j]])
            if shared:
                m, c = corr(keys[i], keys[j], {p for p, _ in shared})
                if m >= MIN_DAYS and c == c:
                    C[i, j] = C[j, i] = c; compared[i, j] = compared[j, i] = True
    return C, compared & (C >= RELATED - 1e-12), compared


def largest_set(keys, C, R, compared, tie="least_together", seed=None, time_limit=900):
    """Rule 4 of the distinct-bets rule (common/distinct_bets.md, "the largest set"): the largest set of `keys` no two
    of which are the same bet (R), solved exactly (an integer program, scipy's milp: the maximum independent set); among
    the sets of that size, the tie-break: "least_together", the lowest sum of C over the held pairs compared (pairs
    not compared add 0), then the first by key order; "related_strength", the lowest sum of each held book's C with the
    books it is the same bet as (the night of 2026-12-17's); `seed`: a random second weight (the rule's own tie-breaks,
    drawn by the judge). Returns (the held keys in `keys` order, solved to optimality)."""
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix
    n = len(keys)
    if n == 0:
        return [], True
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if R[i, j]]

    def independent(nv, extra):
        A = lil_matrix((len(edges) + extra, nv))
        for r, (i, j) in enumerate(edges):
            A[r, i] = 1; A[r, j] = 1
        return A
    cons = [LinearConstraint(independent(n, 0).tocsr(), -np.inf, 1)] if edges else []
    if seed is not None or tie == "related_strength":
        s = np.random.default_rng(seed).random(n) if seed is not None else np.where(R, C, 0).sum(axis=1)
        eps = 1e-3 / (1 + s.max()) / n
        res = milp(-(1.0 - eps * s), constraints=cons, integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": time_limit})
        x = np.round(res.x).astype(int)
        return [keys[i] for i in range(n) if x[i]], bool(res.status == 0)
    res = milp(-np.ones(n), constraints=cons, integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": time_limit})
    size = int(round(-res.fun))
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if compared[i, j] and not R[i, j]]
    nv, ne = n + len(pairs), len(edges)
    A = independent(nv, len(pairs) + 1)
    for r, (i, j) in enumerate(pairs):                      # y_ij >= x_i + x_j - 1: y_ij is 1 when both are held
        A[ne + r, i] = 1; A[ne + r, j] = 1; A[ne + r, n + r] = -1
    A[ne + len(pairs), :n] = 1                              # exactly the largest size
    lo = np.r_[-np.inf * np.ones(ne + len(pairs)), size]; hi = np.r_[np.ones(ne + len(pairs)), size]
    by_key = np.argsort(np.argsort(np.array(keys, dtype=object)))   # each key's rank by name, not by the order found
    c = np.r_[1e-9 * by_key, [C[i, j] for i, j in pairs]]          # the sum; then the first by key
    res2 = milp(c, constraints=[LinearConstraint(A.tocsr(), lo, hi)], integrality=np.r_[np.ones(n), np.zeros(len(pairs))],
                bounds=Bounds(0, 1), options={"time_limit": time_limit})
    x = np.round(res2.x[:n]).astype(int)
    return [keys[i] for i in range(n) if x[i]], bool(res.status == 0 and res2.status == 0)


def erc(S):
    """Equal risk contribution (common/distinct_bets.md, "a share of the portfolio's risk"): the weights, adding up to
    1, at which every book carries the same share of the variance of the weighted sum, on the covariance S (Spinu's
    convex form; Maillard, Roncalli and Teiletche 2010)."""
    from scipy.optimize import minimize
    n = len(S); b = np.ones(n) / n
    f = lambda y: 0.5 * y @ S @ y - b @ np.log(y)
    g = lambda y: S @ y - b / y
    r = minimize(f, np.ones(n) / np.sqrt(np.diag(S).mean()) / n, jac=g, bounds=[(1e-10, None)] * n, method="L-BFGS-B",
                 options={"maxiter": 5000, "ftol": 1e-15, "gtol": 1e-12})
    return r.x / r.x.sum()


def erc_weights(keys, alone):
    """The equal-risk weights of the books `keys`: `alone(keys)`, a frame of each book's daily return on its own (rule
    6 on it alone: the mean over its coins of the day; 0 on a day it has none), on the days read."""
    return dict(zip(keys, erc(alone(list(keys)).fillna(0.0).cov().to_numpy()))) if keys else {}


def common_step5(r):
    """Step 5's answer on the book's common record (`orchestration/common_record/<run>/<id>.json`), None without one."""
    f = STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json"
    return (json.loads(f.read_text()).get("step5") or {}).get("status") if f.exists() else None


def boxes_of(cells):
    """Rule 1's placement as rule 5 reads it: {key: [(regime, box side), ...]}, the boxes each book is placed in, from
    rule 1's rows (`boxes.table`: key, regime, box_side, in_boxes; a row with no regime, a book with no record, is
    not a box). The one place this is read (`choose`; the judge, `reasoning/judge/helper/judge.py`)."""
    c = cells[cells.regime.notna() & cells.in_boxes.astype(bool)]
    return {k: list(zip(g.regime, g.box_side)) for k, g in c.groupby("key")}


def rule5(boxes):
    """Rule 5, the weights: each book's weight is 1 / the largest number of the books sharing one of its boxes.
    `boxes`: {key: [box, ...]} of the books held (a box: (regime, box side)); the weights follow its order. Returns
    (weights, crowd: the number of books in each box). The one place of the rule: `choose` and the judge call it."""
    crowd = {}
    for k in boxes:
        for b in boxes[k]:
            crowd[b] = crowd.get(b, 0) + 1
    return {k: 1 / max(crowd[b] for b in boxes[k]) for k in boxes}, crowd


PARTS_TODAY = {"admit": "paying", "choose": "brief", "weights": "rule5"}   # today's rules 2, 4, 5


def calmar_only(r):
    """A register book step 5 confirmed whose step 6 check, on its own run, failed on the Calmar alone (its result
    file, `06_profitability/<run>/checks/<id>/result.json`); False without one."""
    f = STEPS / "06_profitability" / r["run"] / "checks" / r["id"] / "result.json"
    if r.get("kind") != "confirmed" or not f.exists():
        return False
    return sorted(m["measure"] for m in json.loads(f.read_text()).get("measures", []) if not m.get("passed")) == ["calmar_min"]


def choose(books, cells, related=None, step5=None, parts=None, alone=None):
    """Rules 2, 4 and 5: admitted (paying, step 5 confirmed on its common record, not shown to lose in any box it is
    placed in: t > LOSING_T), unrelated where they share a box (on the days of the boxes they share), weights 1 / n. `related(a, b, regimes)`
    tells whether two books are the same bet on the days of `regimes` (default: on their research records; update.py
    passes their common records'). `step5(row)`: step 5's answer on the common record (default: common_step5). Rule 3
    (one per family) was dropped (the operator, 2026-12-01; the card's decisions).
    `parts` (default PARTS_TODAY, today's rules), each part switchable (the card, "The rules, by version"):
    `admit` "paying" or "paying_or_calmar_only" (also a confirmed book whose step 6 failed on the Calmar alone);
    `choose` "brief" (brief order) or "largest" (the largest set of distinct bets, common/distinct_bets.md; needs
    `related.corr`); `weights` "rule5" or "erc" (equal risk contribution; needs `alone`, each book's daily return on its
    own)."""
    parts = {**PARTS_TODAY, **(parts or {})}
    rows = {r["key"]: r for r in books}
    related = related_on(rows) if related is None else related
    step5 = common_step5 if step5 is None else step5
    inbox = cells[cells.in_boxes]
    boxes = boxes_of(cells)
    losing = inbox[inbox["t"].astype(float) <= LOSING_T].groupby("key").apply(
        lambda g: [f"{p} {s} {bx.shown(x)} (t {bx.shown(t)})" for p, s, x, t in zip(g.regime, g.box_side, g["return"], g["t"])],
        include_groups=False).to_dict()
    log, adm = [], []
    for k in rows:
        if rows[k]["kind"] != "paying" and not (parts["admit"] == "paying_or_calmar_only" and calmar_only(rows[k])):
            continue
        if k not in boxes:
            log.append(f"not admitted (no box): {k}")
        elif (a := step5(rows[k])) != "confirmed":
            log.append(f"not admitted (step 5 on its common record: {a}): {k}")
        elif k in losing:
            log.append(f"not admitted (shown to lose in its box {'; '.join(losing[k])}): {k}")
        else:
            adm.append(k)
    chosen = []
    adm = sorted(adm, key=lambda k: (rows[k].get("made_utc", ""), k))         # brief order; a tie by key
    if parts["choose"] == "largest":
        C, R, compared = same_bet_graph(adm, boxes, related.corr)
        held, optimal = largest_set(adm, C, R, compared)
        if not optimal:
            log.append("the largest set: not solved to optimality within the time limit")
        for k in adm:
            if k in held:
                chosen.append(k)
            else:
                log.append(f"the same bet as {next(adm[j] for j in np.flatnonzero(R[adm.index(k)]) if adm[j] in held)}, "
                           f"left out of the largest set: {k}")
    else:
        for k in adm:
            clash = next((o for o in chosen if (shared := set(boxes[o]) & set(boxes[k]))
                          and related(o, k, {p for p, _ in shared})), None)
            if clash:
                log.append(f"related to {clash} in a shared box: {k}")
            else:
                chosen.append(k)
    weights, crowd = rule5({k: boxes[k] for k in chosen})
    if parts["weights"] == "erc":
        weights = erc_weights(chosen, alone)
    return weights, {k: boxes[k] for k in chosen}, crowd, log


def coin_returns(r, records=""):
    """A book's return and position per coin and day: its in-sample record, or with records="unseen_coins" its
    unseen-coins record (None when it has none)."""
    b = bx.coin_days(STEPS / "04_backtest" / r["run"] / records / "backtests" / r["id"])
    if b is None:
        return None
    b["ret"] = b.groupby(["coin", "window"]).value.pct_change()
    return b.set_index(["day", "coin"])[["ret", "position"]]


def per_coin(weights, rows, records=""):
    """Rule 6, coin by coin: the weighted sum of the books' returns on each of the portfolio's coin-days (a coin and a
    day for which at least one book has a return). Also how often, coin-day by coin-day, the weighted positions add up
    to more than one full position."""
    ret, pos = [], []
    for k, w in weights.items():
        cr = coin_returns(rows[k], records)
        if cr is None:
            continue
        cr = cr[~cr.index.duplicated()]
        ret.append(cr.ret.rename(k) * w); pos.append(cr.position.abs().rename(k) * w)
    R = pd.concat(ret, axis=1); P = pd.concat(pos, axis=1)
    return R.sum(axis=1, min_count=1).dropna(), (P.sum(axis=1) > 1 + 1e-9).mean()


def portfolio(weights, rows, records=""):
    """Rule 6: coin by coin, the weighted sum of the books' returns; then the mean over the coins of that day. Also the
    overlap share (per_coin)."""
    coin_day, over = per_coin(weights, rows, records)
    return coin_day.groupby(level="day").mean().dropna(), over


def sharpe(r):
    """The yearly Sharpe of daily returns, unrounded: what a rule compares (stats shows it rounded)."""
    r = r.fillna(0.0)
    return r.mean() / r.std() * np.sqrt(365)


def stats(r):
    """The measures as a file shows them (rounded for a reader; a rule reads `sharpe`, unrounded)."""
    r = r.fillna(0.0)
    c = (1 + r).cumprod(); fall = float((1 - c / c.cummax()).max()); yearly = c.iloc[-1] ** (365 / len(r)) - 1
    return {"days": len(r), "sharpe": round(sharpe(r), 3), "yearly": round(yearly, 4),
            "worst_fall": round(fall, 4), "calmar": round(yearly / fall, 3) if fall else None}


def main():
    a = argparse.ArgumentParser(); a.add_argument("--version", required=True); args = a.parse_args()
    books = json.loads((REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
    cells = bx.table([r for r in books if r.get("kind", "paying") == "paying"])   # unrounded (boxes.csv is the rounded view)
    cells = cells[cells.regime.notna()]
    weights, boxes, crowd, log = choose(books, cells)
    port, over = portfolio(weights, rows)
    alt_a, over_a = portfolio({k: 1 / len(weights) for k in weights}, rows)
    p1 = pd.read_csv(STEPS / "topics" / "44_review" / "p1_candidates_earning.csv"); p1 = p1[p1.status == "candidate"]
    p4 = {f"{r.run}__{r.id}": 1 / len(p1) for r in p1.itertuples() if f"{r.run}__{r.id}" in rows}
    p4r, over_p4 = portfolio(p4, rows)
    out = FUNC / "portfolios" / args.version; out.mkdir(parents=True, exist_ok=True)
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=STEPS).stdout.strip()
    write_atomic(out / "portfolio.json", json.dumps({"version": args.version, "made_utc": utc_now(), "commit": sha,
        "books": [{"key": k, "weight": round(w, 4), "boxes": [f"{p} {s}" for p, s in boxes[k]]} for k, w in sorted(weights.items(), key=lambda x: -x[1])],
        "box_counts": {f"{p} {s}": n for (p, s), n in sorted(crowd.items())}, "left_out": log}, indent=1))
    m = {"in_sample": {"this version": {**stats(port), "overlap_share": round(over, 4)},
                       "alternative (a): the same books at equal weight": {**stats(alt_a), "overlap_share": round(over_a, 4)},
                       f"P4: its {len(p4)} strategies at equal weight": {**stats(p4r), "overlap_share": round(over_p4, 4)}},
         "unseen_coins": "to judge (next steps 1u)"}
    write_atomic(out / "measures.json", json.dumps(m, indent=1))
    idx = FUNC / "portfolios" / "INDEX.md"
    line = f"| {args.version} | {sha[:10]} | {len(weights)} books | in-sample Sharpe {m['in_sample']['this version']['sharpe']} | unseen coins: to judge |"
    lines = idx.read_text().splitlines() if idx.exists() else ["# Portfolio versions (every version tried stays listed)", "", "| Version | Commit | Books | In-sample | Unseen coins |", "|---|---|---|---|---|"]
    write_atomic(idx, "\n".join([l for l in lines if not l.startswith(f"| {args.version} |")] + [line]) + "\n")
    print(json.dumps(m, indent=1)); print(f"{len(weights)} books; left out: {len(log)}")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
