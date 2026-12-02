"""combine (card: ../card.md): one portfolio version from the register's books, by the card's rules 1 to 6.

  python3 orchestration/combine/helper/combine.py --version NAME

Reads `../boxes.csv` (boxes.py), the register (books.json, the books' daily returns) and each book's record. Writes
`../portfolios/<version>/`: portfolio.json (the books, their boxes and weights), measures.json (in-sample, against
alternative (a) and P4's 20 strategies), and a line in `../portfolios/INDEX.md`. The unseen coins are judged later
(next steps 1u), on the same version.
Why this cannot leak: it reads finished records after the fact; no rule reads a result beyond step 6's answer, step
5's answer on the common record and the sign of a book's return in each of its boxes; rule 5's risk factor reads, for
each day, only returns of the days before it.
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
MIN_DAYS = 365                 # under a year of days of the shared boxes in common: not comparable (common/measures.md)
RISK_DAYS = 365                # rule 5's risk factor: a strategy's volatility over the 365 calendar days before each day
RISK_MIN = 90                  # fewer daily returns in them: its volatility is unknown, its factor 1 (the card, rule 5)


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


def related_on(rows, records="", data=None):
    """Rule 4: whether two books are the same bet, on the days of the boxes they share, on a record (each book read
    once): at least MIN_DAYS such days in common and a correlation in size at or above RELATED."""
    seen = {}

    def of(k):
        if k not in seen:
            seen[k] = coin_day_regimes(rows[k], records, data)
        return seen[k]

    def related(a, b, regimes):
        fa, fb = of(a), of(b)
        if fa is None or fb is None:
            return False
        n, c = shared_days_correlation(fa, fb, regimes)
        return n >= MIN_DAYS and c >= RELATED
    return related


def common_step5(r):
    """Step 5's answer on the book's common record (`orchestration/common_record/<run>/<id>.json`), None without one."""
    f = STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json"
    return (json.loads(f.read_text()).get("step5") or {}).get("status") if f.exists() else None


def choose(books, cells, related=None, step5=None):
    """Rules 2, 4 and 5: admitted (paying, step 5 confirmed on its common record, earning in every box it is placed
    in), unrelated where they share a box (on the days of the boxes they share), weights 1 / n. `related(a, b, regimes)`
    tells whether two books are the same bet on the days of `regimes` (default: on their research records; update.py
    passes their common records'). `step5(row)`: step 5's answer on the common record (default: common_step5). Rule 3
    (one per family) was dropped (the operator, 2026-12-01; the card's decisions)."""
    rows = {r["key"]: r for r in books}
    related = related_on(rows) if related is None else related
    step5 = common_step5 if step5 is None else step5
    inbox = cells[cells.in_boxes]
    boxes = inbox.groupby("key").apply(lambda g: list(zip(g.regime, g.box_side)), include_groups=False).to_dict()
    losing = inbox[~(inbox["return"] > 0)].groupby("key").apply(
        lambda g: [f"{p} {s} {x}" for p, s, x in zip(g.regime, g.box_side, g["return"])], include_groups=False).to_dict()
    log, adm = [], []
    for k in rows:
        if rows[k]["kind"] != "paying":
            continue
        if k not in boxes:
            log.append(f"not admitted (no box): {k}")
        elif (a := step5(rows[k])) != "confirmed":
            log.append(f"not admitted (step 5 on its common record: {a}): {k}")
        elif k in losing:
            log.append(f"not admitted (does not earn in its box {'; '.join(losing[k])}): {k}")
        else:
            adm.append(k)
    chosen = []
    for k in sorted(adm, key=lambda k: (rows[k].get("made_utc", ""), k)):      # brief order; a tie by key
        clash = next((o for o in chosen if (shared := set(boxes[o]) & set(boxes[k]))
                      and related(o, k, {p for p, _ in shared})), None)
        if clash:
            log.append(f"related to {clash} in a shared box: {k}")
        else:
            chosen.append(k)
    crowd = {}
    for k in chosen:
        for b in boxes[k]:
            crowd[b] = crowd.get(b, 0) + 1
    weights = {k: 1 / max(crowd[b] for b in boxes[k]) for k in chosen}
    return weights, {k: boxes[k] for k in chosen}, crowd, log


def coin_returns(r, records=""):
    """A book's return and position per coin and day: its in-sample record, or with records="unseen_coins" its
    unseen-coins record (None when it has none)."""
    b = bx.coin_days(STEPS / "04_backtest" / r["run"] / records / "backtests" / r["id"])
    if b is None:
        return None
    b["ret"] = b.groupby(["coin", "window"]).value.pct_change()
    return b.set_index(["day", "coin"])[["ret", "position"]]


def weight_on(w, days):
    """A book's weight on each of `days`: a number (fixed) or, with the risk factor, its weight by day (daily_weights)."""
    return w.reindex(days).to_numpy() if isinstance(w, pd.Series) else w


def per_coin(weights, rows, records=""):
    """Rule 6, coin by coin: the weighted sum of the books' returns on each of the portfolio's coin-days (a coin and a
    day for which at least one book has a return); a weight is a number or a series by day (daily_weights). Also how
    often, coin-day by coin-day, the weighted positions add up to more than one full position."""
    ret, pos = [], []
    for k, w in weights.items():
        cr = coin_returns(rows[k], records)
        if cr is None:
            continue
        cr = cr[~cr.index.duplicated()]
        wd = weight_on(w, cr.index.get_level_values("day"))
        ret.append(cr.ret.rename(k) * wd); pos.append(cr.position.abs().rename(k) * wd)
    R = pd.concat(ret, axis=1); P = pd.concat(pos, axis=1)
    return R.sum(axis=1, min_count=1).dropna(), (P.sum(axis=1) > 1 + 1e-9).mean()


def portfolio(weights, rows, records=""):
    """Rule 6: coin by coin, the weighted sum of the books' returns; then the mean over the coins of that day. Also the
    overlap share (per_coin)."""
    coin_day, over = per_coin(weights, rows, records)
    return coin_day.groupby(level="day").mean().dropna(), over


def volatility(d, days=None):
    """Rule 5's risk factor, its first word: a book's volatility on each day, the standard deviation of its daily
    returns `d` (rule 6 applied to it alone: the mean over its coins that day) on the RISK_DAYS calendar days before
    the day, the day itself excluded; unknown (NaN) with fewer than RISK_MIN returns in them, or when it is 0. Why this
    cannot leak: the value on day d reads returns of days up to d-1 only, known at the close of d-1, when the position
    that earns day d's return is taken. `days`: the days wanted (default: the book's own)."""
    days = d.index if days is None else days
    if d.empty:
        return pd.Series(np.nan, index=days)
    full = d.reindex(pd.date_range(d.index.min(), max(d.index.max(), days.max()), freq="D"))   # no return: none
    v = full.rolling(f"{RISK_DAYS}D", closed="left", min_periods=RISK_MIN).std()
    return v.where(v > 0).reindex(days)


def daily_weights(weights, rows, records=""):
    """Rule 5 with its risk factor (the card, rule 5): each book's weight on each day is its rule 5 weight times its
    factor that day; for the books whose volatility is known that day, the factor is a reference volatility over its
    own, the reference keeping the sum of their weights equal to the sum of their rule 5 weights; a book whose
    volatility is unknown keeps factor 1. Days: every day on which one of the books has a return. Returns
    ({key: its weight by day}, the factors as a table day x key)."""
    if not weights:
        return {}, pd.DataFrame()
    own = {k: portfolio({k: 1.0}, rows, records)[0] for k in weights}
    days = pd.DatetimeIndex(sorted(set().union(*[set(d.index) for d in own.values()])))
    V = pd.DataFrame({k: volatility(own[k], days) for k in weights}, index=days)
    w5 = pd.Series(weights, dtype=float)
    known = V.notna()
    ref = (known * w5).sum(axis=1) / (w5 / V).sum(axis=1, min_count=1)   # sum of w5 / sum of w5/vol, known books only
    F = V.rdiv(ref, axis=0).where(known, 1.0)
    return {k: (w5[k] * F[k]).rename(k) for k in weights}, F


def stats(r):
    r = r.fillna(0.0)
    c = (1 + r).cumprod(); fall = float((1 - c / c.cummax()).max()); yearly = c.iloc[-1] ** (365 / len(r)) - 1
    return {"days": len(r), "sharpe": round(r.mean() / r.std() * np.sqrt(365), 3), "yearly": round(yearly, 4),
            "worst_fall": round(fall, 4), "calmar": round(yearly / fall, 3) if fall else None}


def main():
    a = argparse.ArgumentParser(); a.add_argument("--version", required=True); args = a.parse_args()
    books = json.loads((REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
    cells = pd.read_csv(FUNC / "boxes.csv")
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
    main()
