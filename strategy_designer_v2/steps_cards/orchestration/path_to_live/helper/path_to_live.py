"""Tests 2, 3 and 4 of a portfolio version on its way to live (card: ../card.md; the definitions and the rules: common/path_to_live.md).

  PRICE_SERIES=joined VENV_PYTHON orchestration/path_to_live/helper/path_to_live.py VERSION --test 2|3|4 [--workers N]

Test 1 is asked of each strategy before the build (tradable.py, called by combine/helper/update.py); test 5 is the bot's (live_preparation/). Each answer is written in
orchestration/combine/portfolios/<VERSION>/path_to_live.json with its figures, its dates, its coins and the commit. A test is asked only after the answer that leads to it.
Nothing here writes a live file: the version's file is made in a scratch folder by the bot's own tool (trading-bot/live/tools/portfolio_from_research.py).
Why this cannot leak: tests 2 and 3 read finished records of the research years; test 4 reads days no research and no build read, once, on strategies and weights frozen
before (forward_record.freeze), against a bar computed on past days only.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
BOT = STEPS.parents[1] / "trading-bot"
for _p in ("orchestration/path_to_live/helper", "orchestration/combine/helper", "orchestration/forward_record/helper", "common"):
    if str(STEPS / _p) not in sys.path:
        sys.path.insert(0, str(STEPS / _p))
import coins as coin_rules  # noqa: E402
import combine as cb  # noqa: E402
import tradable as tr  # noqa: E402
import update as up  # noqa: E402

FROM = "2022-01-01"          # test 3's second line
COSTS = "measured"           # test 3: the one cost set of the return and the fall, "measured" or "engine"; named by the live bot's 336 fills of 2026-12-09 to 23 (fills_cost.py)
MIN_DAYS = 60                # test 4: under it, too early
WORST = 0.10                 # test 4: the share of the past stretches a version must not fall among
LEADS_TO = {3: ("2", "CANDIDATE"), 4: ("3", "BETTER")}
TESTS = {2: "portfolio candidate", 3: "choice", 4: "final test"}


# ---- the rules, on figures alone -----------------------------------------------------------------------------------
def lead(new, live):
    """The new version's lead on the live one, in % a year of their daily returns (logarithms, so that days add up), and what luck explains: the daily
    difference's swing ÷ √days x 365. On the days both have."""
    d = pd.concat([np.log1p(new), np.log1p(live)], axis=1).dropna()
    g = d.iloc[:, 0] - d.iloc[:, 1]
    return {"lead": float(g.mean() * 365), "luck": float(g.std() / len(g) ** 0.5 * 365), "lead_from_2022": float(g[FROM:].mean() * 365), "days": len(g)}


def choice_answer(x):
    return "BETTER" if x["lead"] > x["luck"] and x["lead_from_2022"] > 0 else "KEEP LIVE"


def bar(replay, own, days):
    """The return only the worst 10 % of the stretches of `days` days fall below, in the replay without hindsight brought to the version's own daily swing."""
    r = replay.dropna()
    r = r * own.reindex(r.index).std() / r.std()
    return float(np.expm1(np.log1p(r).rolling(days).sum().dropna().quantile(WORST)))


def final_answer(days, total, limit):
    return "TOO EARLY" if days < MIN_DAYS else "CONFIRMED" if total >= limit else "REJECTED"


# ---- reading a version ---------------------------------------------------------------------------------------------
def rows():
    return {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}


def version(name):
    return json.loads((up.PORTFOLIOS / name / "portfolio.json").read_text())


def weights(name):
    return {b["key"]: b["weight"] for b in version(name)["books"]}


def live_file(name, folder, coins):
    """The version's portfolio file as the bot would trade it, by the bot's tool, in `folder`."""
    out = Path(folder) / name
    r = subprocess.run([sys.executable, "live/tools/portfolio_from_research.py", name, "--coins", ", ".join(c[:-3] for c in coins), "--out", str(out)],
                       cwd=BOT, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{name}: the bot's tool did not write its file: {(r.stderr or r.stdout).strip()[-500:]}")
    return out / "portfolio.json"


# ---- test 2 --------------------------------------------------------------------------------------------------------
def _warm(job):
    """One strategy on one coin, fed its warm-up by the bot's own code: "" when it is ready to decide, else why not."""
    os.chdir(BOT)
    import logging
    logging.getLogger("trading_bot").setLevel(logging.ERROR)
    from live.portfolio_run import Fed
    slot, cutoff = job
    try:
        fed = Fed(slot, cutoff); fed.advance(cutoff)
        return fed.not_ready() or ""
    except Exception as e:
        return f"{slot.strategy.name} on {slot.coin}: {type(e).__name__} {e}"


def last_covered(coins, bars):
    """The last day every price file the strategies read covers, on these coins."""
    ends = []
    for c in coins:
        for b in bars:
            with open(BOT / "local_data" / f"kraken_{c}_{b}.csv", "rb") as f:
                f.seek(-300, 2); ends.append(f.read().decode().strip().rsplit("\n", 1)[-1][:10])
    return min(ends)


def loads(name, coins, workers=4):
    """Does the bot start every strategy of the version on every live coin? Its loader (configs, data), the history the exchange has, then the warm-up of every
    strategy-coin pair on the stored prices. Returns {"pairs", "refused": [why], "warmed_on"}."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor
    if str(BOT) not in sys.path:
        sys.path.append(str(BOT))
    from live.portfolio import PortfolioError, load
    with tempfile.TemporaryDirectory() as tmp:
        f = live_file(name, tmp, coins)
        try:
            p = load(f)
        except PortfolioError as e:
            return {"pairs": 0, "refused": str(e).splitlines()[1:], "warmed_on": None}
        today = dt.datetime.now(dt.timezone.utc).date()
        have = {c: (today - tr.first_day(c)).days for c in coins}
        refused = [f"{s.name} on {c}: needs {n} days of history, {have[c]} on the exchange" for s in p.strategies
                   for n in [tr.config_needs(str(s.config), s.bar)[0]] for c in coins if n > have[c]]
        if refused:                                          # the bot refuses to start: no need to warm the others
            return {"pairs": len(p.strategies) * len(coins), "refused": refused, "warmed_on": None}
        from live.portfolio_run import RunRefused, SimulatedAccount, Start, read_candles
        cutoff = last_covered(coins, sorted({s.bar for s in p.strategies}))
        here = os.getcwd(); os.chdir(BOT)
        try:
            st = Start(p, SimulatedAccount(1000, p.coins), {}, Path(tmp) / "warm", pd.Timestamp(cutoff), lambda c, iv, fetch, day: read_candles(c, iv, fetch, day, cutoff), "own")
            with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as ex:
                refused = [w for w in ex.map(_warm, [(s, st.cutoff) for s in st.slots], chunksize=8) if w]
            return {"pairs": len(st.slots), "refused": refused, "warmed_on": cutoff}
        except RunRefused as e:
            return {"pairs": 0, "refused": str(e).splitlines()[1:], "warmed_on": cutoff}
        finally:
            os.chdir(here)


def candidate(name, workers=4):
    import final_test as ft
    w, live = weights(name), tr.live_coins()
    c = ft.portfolio_checks(w, rows(), up.COMMON)
    b = loads(name, live, workers)
    return {"answer": "CANDIDATE" if c["all_passed"] and not b["refused"] else "NOT A CANDIDATE", "measures": c["checks"], "coins": c["informative"]["coins"],
            "bot_loading": {**b, "refused": b["refused"][:40], "refused_count": len(b["refused"])}, "live_coins": live}


# ---- test 3 --------------------------------------------------------------------------------------------------------
def costs_of(book, which):
    """The venue table the book's trades are charged with: "measured" (Kraken's order book, as the book holds it) or "engine" (the backtest's own costs, every order size)."""
    if which == "measured":
        return book.venue
    import backtest as bt
    return {c: {**v, "fee": bt.engine_cost(c), "spread": 0.0, "slip25": 0.0, "slip250": 0.0} for c, v in book.venue.items()}


def at_same_risk(book, costs):
    """The book sized as the rule says, as traded live on the live coins: the coin and correlation factors of common/sizing.md, then the accepted fall ÷ (2 x its own
    worst fall), that fall read on the same daily returns the test compares (whole units, one cost set for the return and the fall). The file's own factors come from
    the research coins' records, which five live coins do not have. Returns (the book, its factors)."""
    import copy
    import portfolio_book as pb
    import sizing as sz
    cols = [c for c in book.R.columns if book.weights.get(c, 0) > 0]
    accepted = book.file["sizing_source"]["accepted_fall"]
    f = sz.factors(book.R[cols], book.P[cols], pd.Series(book.weights)[cols], [c + "USD" for c in book.coins], accepted)
    new = copy.copy(book)
    new.venue = costs_of(book, costs)
    new.m = np.array([f["correlation_factor"] * f["coin_factor"][c + "USD"] for c in book.coin])
    fall = pb.measures(new.daily())["worst_fall"]
    size = accepted / (sz.PLANNING * fall)
    new.m = new.m * size
    return new, {**f, "worst_fall_at_the_factors": fall, "max_drawdown_factor": round(size, 4), "costs": costs}


def keep(frame, path):
    """The compact copy of what a test decided on, committed: its answer can be read again without a rerun."""
    frame.to_csv(path, compression={"method": "gzip", "mtime": 0})


def choice(name, workers=None):
    import portfolio_book as pb
    with tempfile.TemporaryDirectory() as tmp:
        books = {"new": pb.Book(portfolio=live_file(name, tmp, tr.live_coins())), "live": pb.Book()}
    missing = {}
    for k, b in books.items():
        have = b.R.notna().groupby(b.coin).any().reindex(index=b.coins, columns=list(b.weights)).fillna(False).astype(bool)
        gaps = [f"{pb.short(s)} on {c}" for s in have.columns for c in have.index if not have.loc[c, s]]
        if gaps:
            missing[k] = gaps
    if missing:
        n = sum(map(len, missing.values()))
        return {"answer": None, "why": f"{n} strategy-coin backtests missing: they are run first", "missing": missing}
    if COSTS is None:
        raise SystemExit("test 3 waits for its costs: the live bot's fills say which set is true (fills_cost.py)")
    sized = {k: at_same_risk(b, COSTS) for k, b in books.items()}
    new, live = sized["new"][0].daily(), sized["live"][0].daily()
    x = lead(new, live)
    for k, (b, _) in sized.items():
        keep(b.coin_days(), up.PORTFOLIOS / name / f"test3_{k}.csv.gz")
    show = {k: {**pb.measures(d), "by_year": {int(y): round(float((1 + g).prod() - 1), 4) for y, g in d.groupby(d.index.year)}, "size": sized[k][1]} for k, d in (("new", new), ("live", live))}
    return {"answer": choice_answer(x), **x, "shown": show, "live_version": books["live"].file["research_version"], "coins": books["new"].coins,
            "from": str(new.index.min().date()), "to": str(new.index.max().date())}


# ---- test 4 --------------------------------------------------------------------------------------------------------
def unused_from(name, today=None):
    """The last day before the version's unused days: what its research and build read, never more than the 12 months kept aside."""
    today = today or dt.date.today()
    return max(version(name).get("research_to", coin_rules.LAST_READ), str(today.replace(year=today.year - 1) if today.day != 29 else today - dt.timedelta(days=365)))


def read_final(name, days):
    """The answer on the version's unused days (a frame with portfolio and holding, by day)."""
    own = cb.portfolio(weights(name), rows(), up.COMMON)[0].dropna()
    replay = pd.read_csv(up.PORTFOLIOS / name / "honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]
    total, limit = float((1 + days.portfolio).prod() - 1), bar(replay, own, len(days))
    return {"answer": final_answer(len(days), total, limit), "days": len(days), "from": str(days.index.min().date()), "to": str(days.index.max().date()), "return": total,
            "limit": limit, "shown": {"holding": float((1 + days.holding).prod() - 1),
                                      "by_month": {str(m): round(float((1 + g).prod() - 1), 4) for m, g in days.portfolio.groupby(days.index.to_period("M"))}}}


def final(name, workers=None):
    import forward_record as fr
    from lib import write_atomic
    folder = cb.FUNC / "final_tests" / "unused_days" / name
    if not (folder / "frozen.json").exists():
        folder.mkdir(parents=True, exist_ok=True)
        write_atomic(folder / "frozen.json", json.dumps({**fr.freeze(name), "start_day": unused_from(name), "start_reason": "the last day its research and its build read"}, indent=1) + "\n")
    fr.update(name, sys.executable, folder=folder, engine_root=STEPS / "04_backtest" / "unused_days" / name)
    days = pd.read_csv(folder / "days.csv", index_col="day", parse_dates=True)
    charts = {b["key"]: STEPS / "04_backtest" / "unused_days" / name / b["run"] / b["id"] / "chart_bars.csv.gz"
              for b in json.loads((folder / "frozen.json").read_text())["books"]}
    keep(pd.concat({k: fr.day_returns(f).ret for k, f in charts.items()}, axis=1).round(6), folder / "strategy_coin_days.csv.gz")
    return {**read_final(name, days), "coins": coin_rules.common_record_coins(), "record": str(folder.relative_to(STEPS))}


# ---- asking --------------------------------------------------------------------------------------------------------
def ask(name, test, workers=4):
    f = up.PORTFOLIOS / name / "path_to_live.json"
    said = json.loads(f.read_text()) if f.exists() else {}
    if test in LEADS_TO:
        before, needed = LEADS_TO[test]
        got = (said.get(before) or {}).get("answer")
        if got != needed:
            raise SystemExit(f"{name}: test {test} is asked after test {before} answers {needed}; it says {got or 'nothing yet'}")
    if test == 4 and (said.get("4") or {}).get("answer") in ("CONFIRMED", "REJECTED"):
        raise SystemExit(f"{name}: the final test is taken once; it answered {said['4']['answer']}")
    res = {2: candidate, 3: choice, 4: final}[test](name, workers)
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=STEPS).stdout.strip()
    said[str(test)] = {"test": TESTS[test], "asked_utc": cb.utc_now(), "commit": sha, **res}
    cb.write_atomic(f, json.dumps(said, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x)) + "\n")
    return said[str(test)]


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("version"); a.add_argument("--test", type=int, choices=(2, 3, 4), required=True); a.add_argument("--workers", type=int, default=4)
    x = a.parse_args()
    if os.environ.get("PRICE_SERIES") != "joined":
        raise SystemExit("tests 2 to 4 are run on the joined prices: PRICE_SERIES=joined (common/path_to_live.md)")
    r = ask(x.version, x.test, x.workers)
    print(f"{x.version}, test {x.test} ({r['test']}): {r['answer'] or 'no answer: ' + r['why']}")


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
