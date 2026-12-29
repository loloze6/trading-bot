"""Steps 10 to 12 (update.py, final_test.py) on hand-made records: a changed list of candidates builds a version, an
unchanged one does not, readiness against holding, the final test's refusals and its record written before the run."""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boxes as bx  # noqa: E402
import combine as cb  # noqa: E402
import update as up  # noqa: E402
import final_test as ft  # noqa: E402
import fake_records  # noqa: E402  (common/fake_records.py)

COINS = ["AUSD", "BUSD"]
N = 1500
OLD_INDEX = ("# Portfolio versions (every version tried stays listed)\n\n| Version | Commit | Books | In-sample | Unseen coins |\n"
             "|---|---|---|---|---|\n| v2b | b30c67e224 | 10 books | in-sample Sharpe 2.055 | unseen coins Sharpe 1.008 |\n")


def closes(seed, drift=0.0, vol=0.03):
    rng = np.random.default_rng(seed)
    return 100 * np.cumprod(1 + drift + vol * rng.standard_normal(N))


@pytest.fixture
def world(tmp_path, monkeypatch):
    """A repository in miniature: two coins' daily files, an empty register, the old INDEX with v2b."""
    days = pd.date_range("2019-01-01", periods=N, freq="D")
    data = tmp_path / "data"; data.mkdir()
    close = {c: closes(i, drift=0.001, vol=0.02) for i, c in enumerate(COINS)}
    for c in COINS:
        pd.DataFrame({"timestamp": days.strftime("%Y-%m-%d"), "close": close[c]}).to_csv(data / f"kraken_{c}_1d.csv", index=False)
    func = tmp_path / "orchestration" / "combine"; (func / "portfolios").mkdir(parents=True)
    (func / "portfolios" / "INDEX.md").write_text(OLD_INDEX)
    reg = tmp_path / "register"; reg.mkdir()
    (reg / "books.json").write_text("[]")
    monkeypatch.setattr(cb, "STEPS", tmp_path); monkeypatch.setattr(cb, "FUNC", func); monkeypatch.setattr(cb, "REG", reg)
    monkeypatch.setattr(up, "PORTFOLIOS", func / "portfolios"); monkeypatch.setattr(ft, "MARKS", func / "final_tests")
    monkeypatch.setattr(up.bx, "DATA", data)
    # the tests below were written for the rules of v18 to v24 (brief order, rule 5): pinned to them; the set in force
    # since 2026-12-20 ("distinct_bets") has its own test
    monkeypatch.setattr(up, "IN_FORCE", "brief_order"); monkeypatch.setattr(up, "RULES", up.RULES_BRIEF_ORDER)
    monkeypatch.setattr(up, "enter", lambda keys, rows: (list(keys), {}))     # hand-made books have no plan: test 1's live checks have their own test
    return {"root": tmp_path, "days": days, "data": data, "close": close, "reg": reg, "func": func}


def chart(w, records, run, rid, value, coins=COINS):
    """A hand-made chart file: long on every day, its value as given per coin."""
    d = w["root"] / "04_backtest" / run / records / "backtests" / rid; d.mkdir(parents=True, exist_ok=True)
    pd.concat([pd.DataFrame({"coin": c, "window": "w1", "timestamp": w["days"].strftime("%Y-%m-%d"), "close": w["close"][c],
                             "forecast": 0.0, "position": 0.5, "value": value(c)}) for c in coins]).to_csv(d / "chart_bars.csv.gz", index=False)
    fake_records.complete(d)


def plan_files(w, run, rid, config, plan=True, record=False):
    """A book's plan and config (03_test_plan), its step 5 measure.py (05_verification) and, with record=True, its
    record's config (04_backtest), as common_record.find_plan looks for them."""
    root = w["root"]
    if plan:
        (root / "03_test_plan" / run / "plans").mkdir(parents=True, exist_ok=True)
        (root / "03_test_plan" / run / "plans" / f"{rid}.md").write_text("---\n---\n")
        (root / "03_test_plan" / run / "plans" / f"{rid}_config.json").write_text(json.dumps(config))
        (root / "05_verification" / run / "verdicts" / rid).mkdir(parents=True, exist_ok=True)
        (root / "05_verification" / run / "verdicts" / rid / "measure.py").write_text("def measure(bars): pass\n")
    if record:
        (root / "04_backtest" / run / "backtests" / rid).mkdir(parents=True, exist_ok=True)
        (root / "04_backtest" / run / "backtests" / rid / "config.json").write_text(json.dumps(config))


def add_book(w, n, kind="paying", common=True, value=None, rid=None, step5="confirmed", run="x_run", plan=True):
    """Register book n, with its common record unless common=False (`rid`: its plan id, by default its own idea;
    `step5`: step 5's answer on its common record; `plan`: its plan in its own run, else none)."""
    rid = rid or f"{n:03d}-01_book-{n}_1d"
    rng = np.random.default_rng(100 + n)
    plan_files(w, run, rid, {"book": n}, plan=plan)
    value = value or (lambda c: 1000 * np.cumprod(1 + 0.002 + 0.01 * rng.standard_normal(N)))
    if common:
        chart(w, "common", run, rid, value)
        j = w["root"] / "orchestration" / "common_record" / run; j.mkdir(parents=True, exist_ok=True)
        (j / f"{rid}.json").write_text(json.dumps({"step5": {"status": step5}}))
    books = json.loads((w["reg"] / "books.json").read_text())
    books.append({"key": f"{run}__{rid}", "run": run, "id": rid, "kind": kind, "side": "long", "made_utc": f"2026-11-0{n}T00:00:00"})
    (w["reg"] / "books.json").write_text(json.dumps(books))
    return f"{run}__{rid}"


def test_no_common_record_builds_nothing(world):
    add_book(world, 1, common=False)
    add_book(world, 2, kind="confirmed")
    before = sorted(p.relative_to(world["func"]) for p in world["func"].rglob("*"))
    name, why = up.update(world["data"])
    assert name is None and "no candidate" in why
    assert (world["func"] / "portfolios" / "INDEX.md").read_text() == OLD_INDEX          # byte-identical
    assert sorted(p.relative_to(world["func"]) for p in world["func"].rglob("*")) == before


def test_a_changed_list_builds_the_next_version_and_an_unchanged_one_does_not(world):
    a, b = add_book(world, 1), add_book(world, 2)
    add_book(world, 3, kind="confirmed")                    # confirmed only: not a candidate
    name, m = up.update(world["data"])
    assert name == "v3"                                     # after v2b
    p = json.loads((world["func"] / "portfolios" / "v3" / "portfolio.json").read_text())
    assert p["candidates"] == sorted([a, b]) and p["records"] == "common"
    assert {x["key"] for x in p["books"]} == {a, b}         # unrelated: both kept
    assert (world["func"] / "portfolios" / "v3" / "boxes.csv").exists()
    idx = (world["func"] / "portfolios" / "INDEX.md").read_text()
    assert idx.startswith(OLD_INDEX) and up.SECTION in idx and "| v3 |" in idx

    snapshot = idx
    name, why = up.update(world["data"])
    assert name is None and "those of v3" in why
    assert (world["func"] / "portfolios" / "INDEX.md").read_text() == snapshot

    add_book(world, 4)
    name, _ = up.update(world["data"])
    assert name == "v4"
    assert len(json.loads((world["func"] / "portfolios" / "v4" / "portfolio.json").read_text())["candidates"]) == 3


def test_ready_when_its_sharpe_is_above_holding(world):
    add_book(world, 1); add_book(world, 2)
    _, m = up.update(world["data"])
    v, h = m["portfolio_coins"]["this version"], m["portfolio_coins"][up.HOLDING]
    assert m["ready"] is True and v["sharpe"] > h["sharpe"]
    assert v["days"] == h["days"]                            # the same days
    assert "| ready |" in (world["func"] / "portfolios" / "INDEX.md").read_text()


def test_not_ready_when_it_earns_less_than_holding(world):
    # a small gain in a wide noise, the same on both coins: it earns in each of its boxes (admitted, rule 2 per box;
    # seed 36 is one where it does on these coins) but its Sharpe (0.15) is below holding's (0.53). Half the coin's
    # move, used until 2026-12-02, loses in one box of these coins and is no longer admitted.
    z = np.random.default_rng(36).standard_normal(N)
    add_book(world, 1, value=lambda c: 1000 * np.cumprod(1 + 0.0003 + 0.012 * z))
    _, m = up.update(world["data"])
    assert m["portfolio_coins"]["this version"] is not None and m["ready"] is False
    assert "| not ready |" in (world["func"] / "portfolios" / "INDEX.md").read_text()


def test_holding_is_the_equal_weight_mean_of_the_coins_returns(world):
    k = add_book(world, 1)
    rows = {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}
    h = up.holding({k: 1.0}, rows)
    expect = pd.concat([pd.Series(world["close"][c], index=world["days"]).pct_change() for c in COINS], axis=1).mean(axis=1).dropna()
    assert np.allclose(h.values, expect.values) and len(h) == N - 1


def test_holding_is_read_from_the_data_files_whatever_the_order_of_the_books(world):
    """A10: a second book whose record has one coin, fewer days and other closes moves neither holding nor its days."""
    a = add_book(world, 1)
    b = add_book(world, 2, common=False)
    d = world["root"] / "04_backtest" / "x_run" / "common" / "backtests" / "002-01_book-2_1d"; d.mkdir(parents=True)
    short = 400
    pd.DataFrame({"coin": "AUSD", "window": "w1", "timestamp": world["days"][:short].strftime("%Y-%m-%d"),
                  "close": np.round(world["close"]["AUSD"][:short], 0) + 7, "forecast": 0.0, "position": 0.5,
                  "value": 1000 * np.cumprod(1 + 0.001 + 0.01 * np.random.default_rng(5).standard_normal(short))}
                 ).to_csv(d / "chart_bars.csv.gz", index=False)
    fake_records.complete(d)
    rows = {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}
    one, other = up.holding({a: 0.5, b: 0.5}, rows), up.holding({b: 0.5, a: 0.5}, rows)
    assert one.equals(other)
    expect = pd.concat([pd.Series(world["close"][c], index=world["days"]).pct_change() for c in COINS], axis=1).mean(axis=1).dropna()
    assert np.allclose(one.values, expect.values) and len(one) == N - 1
    m1, m2 = up.measure({a: 0.5, b: 0.5}, rows), up.measure({b: 0.5, a: 0.5}, rows)
    assert m1[up.HOLDING] == m2[up.HOLDING] and m1["this version"] == m2["this version"]


def test_holding_has_no_return_on_a_day_whose_previous_day_is_missing(world):
    k = add_book(world, 1)
    f = world["data"] / "kraken_AUSD_1d.csv"
    d = pd.read_csv(f); d.drop(index=[700]).to_csv(f, index=False)             # a hole of one day in AUSD's file
    rows = {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}
    by_coin = up.holding_coin_days({k: 1.0}, rows)
    gone = by_coin[by_coin.isna()].index.tolist()
    assert gone == [(world["days"][700], "AUSD"), (world["days"][701], "AUSD")]
    h = up.holding({k: 1.0}, rows)
    b = pd.Series(world["close"]["BUSD"], index=world["days"]).pct_change()
    assert np.isclose(h.loc[world["days"][701]], b.loc[world["days"][701]])    # that day: the other coin alone
    assert up.measure({k: 1.0}, rows)[up.HOLDING]["coin_days_without_a_close_to_close"] == 2


def test_the_return_at_a_worst_fall_of_20_percent_on_a_series_whose_answer_is_known():
    """A11: ten days of +1 %, one day of -5 %, ten days of +1 %: the only fall is the -5 % day, so the scale is 4."""
    r = pd.Series([0.01] * 10 + [-0.05] + [0.01] * 10)
    a = up.at_fall(r)
    assert a["scale"] == 4.0
    assert np.isclose(a["yearly"], round((1.04 ** 20 * 0.80) ** (365 / 21) - 1, 4))
    assert np.isclose(up.worst_fall(a["scale"] * r), 0.20)
    assert up.at_fall(pd.Series([0.01] * 30)) is None                          # never falls: no scale
    assert up.at_fall(r, fall=0.10)["scale"] == 2.0
    assert up.at_fall(pd.Series([0.01] * 10 + [-0.5] + [0.01] * 10))["scale"] == 0.4     # a deep fall: a scale under 1


def test_a_version_shows_its_return_at_a_20_percent_fall_and_ready_does_not_read_it(world):
    add_book(world, 1); add_book(world, 2)
    name, m = up.update(world["data"])
    v = m["portfolio_coins"]["this version"]
    day, _ = cb.portfolio({b["key"]: b["weight"] for b in json.loads(
        (world["func"] / "portfolios" / name / "portfolio.json").read_text())["books"]},
        {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}, up.COMMON)
    assert np.isclose(up.worst_fall(v[up.AT_FALL]["scale"] * day), 0.20, atol=2e-3)       # the scale is stored rounded
    assert m["ready"] == (v["sharpe"] > m["portfolio_coins"][up.HOLDING]["sharpe"])
    line = next(l for l in (world["func"] / "portfolios" / "INDEX.md").read_text().splitlines() if l.startswith(f"| {name} |"))
    assert f"(x {v[up.AT_FALL]['scale']})" in line and line.count("|") == up.HEADER[0].count("|")


def test_measure_again_adds_a_file_and_leaves_the_version_as_built(world):
    add_book(world, 1); add_book(world, 2)
    name, m = up.update(world["data"])
    folder = world["func"] / "portfolios" / name
    before = {f.name: f.read_bytes() for f in folder.iterdir()}
    again = up.measure_again(name)
    assert {f.name: f.read_bytes() for f in folder.iterdir() if f.name != "measured_again.json"} == before
    assert again["portfolio_coins"]["this version"]["sharpe"] == m["portfolio_coins"]["this version"]["sharpe"]
    assert json.loads((folder / "measured_again.json").read_text())["ready"] == m["ready"]


def fake_run_book(w, seen, plans=None):
    """In place of step 4: the book's chart files on the final coins (two trades a coin: one closed inside the window,
    one forced at its last bar), after checking the record was written first; `plans` collects the plan it was given."""
    def run(r, plan, python, coin_list=None):
        rec = json.loads(ft.mark(coin_list).read_text())
        seen.append(rec["status"])
        if plans is not None:
            plans.append(plan)
        g = ft.group(coin_list)
        chart(w, g, r["run"], r["id"], lambda c: 1000 * np.cumprod(1 + 0.002 + 0.01 * np.random.default_rng(7).standard_normal(N)))
        days = w["days"].strftime("%Y-%m-%d")
        pd.DataFrame([{"coin": c, "window": "w1", "entry_time": days[1], "exit_time": e, "direction": 1, "entry_price": 1,
                       "exit_price": 1, "realized_return": 0.0} for c in COINS for e in (days[10], days[-1])]).to_csv(
            w["root"] / "04_backtest" / r["run"] / g / "backtests" / r["id"] / "chart_trades.csv.gz", index=False)
        return COINS
    return run


def test_the_final_test_refuses_a_version_not_ready_and_a_used_group(world, monkeypatch):
    def half(c):
        r = pd.Series(world["close"][c]).pct_change().fillna(0).values
        return 1000 * np.cumprod(1 + 0.5 * r - 0.0002)
    add_book(world, 1, value=half)
    up.update(world["data"])                                 # v3, not ready
    with pytest.raises(SystemExit, match="not ready"):
        ft.final_test("v3", "python3", run_book=fake_run_book(world, []))
    with pytest.raises(SystemExit, match="no measures.json"):
        ft.final_test("v2b", "python3", run_book=fake_run_book(world, []))
    assert not ft.mark().exists()

    add_book(world, 2); add_book(world, 3)
    up.update(world["data"])                                 # v4
    assert json.loads((world["func"] / "portfolios" / "v4" / "measures.json").read_text())["ready"] is True
    seen = []
    rec = ft.final_test("v4", "python3", run_book=fake_run_book(world, seen))
    assert seen and set(seen) == {"started"}                 # the record existed before every run
    saved = json.loads(ft.mark().read_text())
    assert saved["status"] == "done" and saved["version"] == "v4"
    assert saved["measures_expected"]["step 11 on the portfolio coins"]["this version"]["sharpe"] is not None
    m = json.loads((world["func"] / "portfolios" / "v4" / "measures.json").read_text())
    assert m["final_test"]["this version"]["coins"] == COINS
    assert f"| {ft.group()}: " in (world["func"] / "portfolios" / "INDEX.md").read_text()

    with pytest.raises(SystemExit, match="already made"):    # once per final group
        ft.final_test("v4", "python3", run_book=fake_run_book(world, []))


def test_a_final_test_that_fails_still_uses_the_group(world):
    add_book(world, 1); add_book(world, 2)
    up.update(world["data"])
    def broken(r, plan, python, coin_list=None):
        raise RuntimeError("the engine stopped")
    with pytest.raises(RuntimeError):
        ft.final_test("v3", "python3", run_book=broken)
    assert json.loads(ft.mark().read_text())["status"] == "started"
    with pytest.raises(SystemExit, match="already made"):
        ft.final_test("v3", "python3", run_book=broken)


def test_the_final_test_refuses_a_version_whose_strategies_left_the_register(world):
    """Operator, 2026-12-01: the register reads one generation; a version built before holds strategies that left it.
    Refused before the mark, so the final group stays unused."""
    add_book(world, 1); add_book(world, 2)
    up.update(world["data"])
    books = json.loads((world["reg"] / "books.json").read_text())
    (world["reg"] / "books.json").write_text(json.dumps(books[1:]))
    with pytest.raises(SystemExit, match="no longer in the register"):
        ft.final_test("v3", "python3", run_book=fake_run_book(world, []))
    assert not ft.mark().exists()


def two_books_one_plan_elsewhere(w):
    """Book 1 with its plan in its own run; book 2 in a run that reran another run's plan (as paying_rerun_run): no
    plan there, its record's config equal to the plan's config in src_run (common_record.find_plan)."""
    a = add_book(w, 1)
    rid = "002-01_book-2_1d"
    b = add_book(w, 2, rid=rid, run="rerun_run", plan=False)
    plan_files(w, "rerun_run", rid, {"book": 2}, plan=False, record=True)
    plan_files(w, "src_run", rid, {"book": 2})
    return a, b


def test_the_final_test_finds_each_plan_as_step_9_and_reports_and_leaves_the_decision_to_the_operator(world, monkeypatch):
    """The operator, 2026-12-02: the plans found as step 9 finds them; the report: (a) step 6's checks on the
    portfolio on the final coins, (b) the analysis on the final records in the test's own folder (no direction),
    (c) step 6's checks on the portfolio coins; the workflow's bar as information; the decision left to the operator;
    nothing else started. The final group stood in for by the two hand-made coins (`coin_list`)."""
    a, b = two_books_one_plan_elsewhere(world)
    name, _ = up.update(world["data"])
    started = []
    real_run = ft.subprocess.run
    monkeypatch.setattr(ft.subprocess, "run", lambda cmd, *x, **k: started.append(cmd) or real_run(cmd, *x, **k))
    seen, given = [], []
    rec = ft.final_test(name, "python3", run_book=fake_run_book(world, seen, given), coin_list=COINS, data=world["data"])
    g = ft.group(COINS)
    assert g == "final_AUSD-BUSD" and ft.mark(COINS).exists() and not ft.mark().exists()
    assert sorted(Path(x).parts[-3] for x in given) == ["src_run", "x_run"]           # book 2's plan from src_run
    assert rec["plans"][b] == {"plan": f"03_test_plan/src_run/plans/002-01_book-2_1d.md",
                               "measure": "05_verification/src_run/verdicts/002-01_book-2_1d/measure.py",
                               "found_in": ["src_run"]}
    saved = json.loads(ft.mark(COINS).read_text())
    assert saved["says"] == "result; the operator decides go or no-go" and "go" not in saved
    assert saved["decision"] == {"go_or_no_go": None, "by": None, "date": None, "why": None}
    v, h = saved["result"]["this version"], saved["result"][up.HOLDING]                   # far from the edge: the
    assert saved["workflow_bar"]["met"] == (v["sharpe"] > 0 and v["sharpe"] > h["sharpe"])   # shown values agree
    assert "ready" not in saved["result"] and "above_0" not in saved["result"]                # the verdicts: not stored
    assert saved["workflow_bar"]["decides"].startswith("nothing")
    keys = [k for k, _, _ in ft.cp.MEASURES]
    for part in ("final_coins", "portfolio_coins"):                                 # (a) and (c)
        r = saved["report"][part]
        assert [x["measure"] for x in r["checks"]] == keys
        assert all({"value", "threshold", "comparison", "passed"} <= set(x) for x in r["checks"])
    fin = saved["report"]["final_coins"]
    assert abs(fin["checks"][0]["value"] - saved["result"]["this version"]["sharpe"]) < 1e-3   # one portfolio, one Sharpe
    assert fin["informative"]["trades"] == 2 * len(COINS)       # 2 books x 2 coins x 1 trade (the forced close not counted)
    assert fin["checks"][4]["value"] == 4 / fin["informative"]["coin_days"]
    out = world["func"] / "final_tests" / g                                          # (b), in the test's own folder
    assert {p.name for p in (out / "analysis").iterdir()} == {"analysis.md", "periods.csv", "contributions.csv.gz"}
    assert "Parts 5 and 6" in (out / "analysis" / "analysis.md").read_text()
    text = (out / "report.md").read_text()
    assert "the operator decides go or no-go" in text and "(a) final coins" in text and "(c) portfolio coins" in text
    m = json.loads((world["func"] / "portfolios" / name / "measures.json").read_text())
    assert m["final_test"]["says"] == saved["says"] and "go" not in m["final_test"]
    assert "the operator decides" in (world["func"] / "portfolios" / "INDEX.md").read_text()
    assert all(c[:2] == ["git", "rev-parse"] for c in started)                         # nothing else started


def test_a_version_with_a_plan_not_found_is_refused_before_the_mark(world):
    """FINAL_TEST_PREP_RUN, finding 1: a plan read at run time and missing would stop the test half-way, the group used."""
    add_book(world, 1)
    rid = "002-01_book-2_1d"
    add_book(world, 2, rid=rid, run="rerun_run", plan=False)
    plan_files(world, "rerun_run", rid, {"book": 2}, plan=False, record=True)        # no run holds its plan
    name, _ = up.update(world["data"])
    assert json.loads((world["func"] / "portfolios" / name / "measures.json").read_text())["ready"] is True
    with pytest.raises(SystemExit, match="plan of 1 strategies cannot be found"):
        ft.final_test(name, "python3", run_book=fake_run_book(world, []))
    assert not ft.mark().exists() and not (world["func"] / "final_tests").exists()


def test_the_final_windows_are_step_9s_past_each_coins_first_90_days(tmp_path):
    wins = [{"label": l, "test": {"start": a, "end": b}} for l, a, b in
            (("2016-01", "2016-01-01", "2016-04-30"), ("2020-05", "2020-05-01", "2020-08-31"), ("2020-09", "2020-09-01", "2020-12-31"))]
    (tmp_path / "w.json").write_text(json.dumps(wins))
    for coin, start in (("OLD", "2014-03-01"), ("NEW", "2020-06-01")):
        d = pd.date_range(start, "2026-11-26", freq="D")
        pd.DataFrame({"timestamp": d.strftime("%Y-%m-%d"), "close": 1.0}).to_csv(tmp_path / f"kraken_{coin}USD_1d.csv", index=False)
    usable = lambda c, start: ft.coins.usable(c, start, data=tmp_path)
    per = ft.cr.coin_windows(wins, ["OLD", "NEW"], usable, data=tmp_path)   # step 12 runs on step 9's runner and rule
    assert per["OLD"] == ([1, 2, 3], {})                                    # the windows' numbers in the file
    assert per["NEW"] == ([3], {"the coin's first 90 days": [1, 2]})        # 91st day: 2020-08-30
    year = 365 * 86400                                                      # with a plan's warm-up of a year
    per = ft.cr.coin_windows(wins, ["OLD", "NEW"], usable, year, tmp_path)
    assert per["OLD"][0] == [1, 2, 3] and per["NEW"][0] == []
    assert per["NEW"][1]["the coin's history is shorter than the plan's warm-up: 365 days asked"] == [3]


def test_two_variants_of_one_idea_both_enter_when_unrelated(world):
    """Rule 3 (one per family) dropped (the operator, 2026-12-01): a follow-up of the same brief idea is not left out
    for its family; only rule 4 can leave it out."""
    a = add_book(world, 1)
    b = add_book(world, 2, rid="001-01.b1_book-1-variant_1d")
    name, _ = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / name / "portfolio.json").read_text())
    assert {x["key"] for x in p["books"]} == {a, b} and p["left_out"] == []


def test_the_same_bet_twice_is_left_out_on_the_days_of_the_shared_boxes(world):
    """Rule 4: the same returns in the same boxes: the later one is left out, related to the first."""
    v = lambda c: 1000 * np.cumprod(1 + 0.002 + 0.01 * np.random.default_rng(7 + COINS.index(c)).standard_normal(N))
    a, b = add_book(world, 1, value=v), add_book(world, 2, value=v)
    name, _ = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / name / "portfolio.json").read_text())
    assert [x["key"] for x in p["books"]] == [a] and p["left_out"] == [f"related to {a} in a shared box: {b}"]


def test_the_correlation_is_read_on_the_days_of_the_shared_boxes_only():
    """common/regime.md, "the days of a shared box": two books equal on the days of regime A, opposite on the days of
    B; on A's days they are one bet (1), on every day they are not; each day's return is the mean over its coins."""
    days = pd.date_range("2020-01-01", periods=800, freq="D")
    rng = np.random.default_rng(1)
    x = 0.01 * rng.standard_normal(len(days))
    reg = np.where(np.arange(len(days)) % 2 == 0, "rising calm", "choppy calm")
    idx = pd.MultiIndex.from_product([days, ["AUSD", "BUSD"]], names=["day", "coin"])
    fa = pd.DataFrame({"ret": np.repeat(x, 2), "regime": np.repeat(reg, 2)}, index=idx)
    fb = pd.DataFrame({"ret": np.repeat(np.where(reg == "rising calm", x, -x), 2), "regime": np.repeat(reg, 2)}, index=idx)
    n, c = cb.shared_days_correlation(fa, fb, {"rising calm"})
    assert n == 400 and abs(c - 1) < 1e-12
    n, c = cb.shared_days_correlation(fa, fb, {"rising calm", "choppy calm"})
    assert n == 800 and c < 0.2
    assert cb.RELATED == 0.6 and cb.MIN_DAYS == 365          # the provisional bar (the card, rule 4)


def test_a_candidate_not_confirmed_on_its_common_record_is_not_admitted(world):
    """Rule 2 (the operator, 2026-12-02): step 5 confirmed on the common record; step 6's answer there is not asked."""
    a = add_book(world, 1)
    b = add_book(world, 2, step5="inconclusive")
    name, _ = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / name / "portfolio.json").read_text())
    assert [x["key"] for x in p["books"]] == [a]
    assert p["left_out"] == [f"not admitted (step 5 on its common record: inconclusive): {b}"]


def test_a_candidate_shown_to_lose_in_a_box_it_is_placed_in_is_not_admitted():
    """Rule 2 per box (the operator, 2026-12-02), read on evidence (topic 63, the operator 2026-12-06): one box where its
    return is shown negative (t at or below -2, step 5's level) keeps it out, with the box named; a box whose mean is
    below 0 within its noise does not."""
    def cell(k, p, s, ret, t, inb=True):
        return {"key": k, "regime": p, "box_side": s, "in_boxes": inb, "return": ret, "t": t, "return_in_boxes": 0.001}
    books = [{"key": k, "run": "r", "id": k, "kind": "paying", "made_utc": f"2026-11-0{i}"} for i, k in enumerate("abc", 1)]
    cells = pd.DataFrame([cell("a", "rising calm", "long", 0.002, 1.5), cell("a", "choppy calm", "long", 0.0005, 0.3),
                          cell("b", "rising calm", "long", 0.004, 2.5), cell("b", "falling calm", "long", -0.001, -2.4),
                          cell("b", "falling calm", "short", -0.5, -9.0, inb=False),        # not placed there: not read
                          cell("c", "falling agitated", "long", -0.00001, -0.01)])           # below 0 within its noise
    w, boxes, crowd, log = cb.choose(books, cells, related=lambda *x: False, step5=lambda r: "confirmed")
    assert set(w) == {"a", "c"}
    assert log == ["not admitted (shown to lose in its box falling calm long -0.001 (t -2.4)): b"]
    assert cb.LOSING_T == -2.0


def test_a_change_of_the_rules_that_gives_the_same_portfolio_builds_nothing(world, monkeypatch):
    """The same candidates under other rules: a version only when the strategies held or their weights differ (common/path_to_live.md, 2026-12-22); what was
    looked at is kept, so the next call does not build again."""
    add_book(world, 1)
    first, _ = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / first / "portfolio.json").read_text())
    assert p["rules"] == up.RULES
    assert up.update(world["data"])[0] is None                                  # nothing changed: nothing written
    monkeypatch.setattr(up, "RULES", {**up.RULES, "4 unrelated": "another bar"})
    second, said = up.update(world["data"])
    assert first == "v3" and second is None and "the same strategies and weights as v3" in said           # v3: after v2b
    seen = json.loads((world["func"] / "portfolios" / up.UNCHANGED).read_text())
    assert seen["same_as"] == "v3" and seen["rules"]["4 unrelated"] == "another bar"
    assert "no new version" in up.update(world["data"])[1]                      # looked at once
    add_book(world, 2)                                                          # a portfolio that differs is built, with the rules in force
    third, _ = up.update(world["data"])
    assert third == "v4"
    assert json.loads((world["func"] / "portfolios" / third / "portfolio.json").read_text())["rules"]["4 unrelated"] == "another bar"


def test_a_version_without_rules_was_built_by_the_rules_before(world):
    """A version built before `rules` was recorded (v1 to v7) is read as built by RULES_BEFORE: with the same
    candidates, the current rules give a new version."""
    k = add_book(world, 1)
    old = world["func"] / "portfolios" / "v7"; old.mkdir()
    (old / "portfolio.json").write_text(json.dumps({"version": "v7", "candidates": [k], "books": []}))
    idx = world["func"] / "portfolios" / "INDEX.md"
    idx.write_text(idx.read_text() + "| v7 | 0000000000 | 1 | 0 | - | - | not ready | not made |\n")
    assert up.last_list() == ("v7", [k], up.RULES_BEFORE) and up.RULES_BEFORE != up.RULES
    name, _ = up.update(world["data"])
    assert name == "v8"


def test_rule_2_reads_the_unrounded_evidence_and_the_file_shows_it_rounded(world, monkeypatch):
    """NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md, fix (1), with rule 2 on evidence (topic 63): a decision reads the box's
    numbers unrounded (a t of -2.000004 is at or below -2 though the file shows -2.0 for both); boxes.csv shows them
    rounded."""
    a, b = add_book(world, 1), add_book(world, 2)
    real = up.bx.read_book

    def tiny(record, data=None, **o):
        res = real(record, data=data, **o)
        for k in res["boxes"]:
            res["cells"][k] = {**res["cells"][k], "return": -3.7e-6,
                               "t": -1.999996 if "001-01" in str(record) else -2.000004}
        return res
    monkeypatch.setattr(up.bx, "read_book", tiny)
    name, _ = up.update(world["data"])
    folder = world["func"] / "portfolios" / name
    p = json.loads((folder / "portfolio.json").read_text())
    assert [x["key"] for x in p["books"]] == [a]
    assert any(l.startswith("not admitted (shown to lose in its box") and l.endswith(b) for l in p["left_out"])
    shown = pd.read_csv(folder / "boxes.csv")
    assert set(shown[shown.in_boxes]["return"].abs()) == {0.0} and set(shown[shown.in_boxes]["t"]) == {-2.0}


def test_ready_reads_the_unrounded_sharpes(world, monkeypatch):
    """NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md, fix (1), one rule: step 11's ready compares the Sharpes themselves; a
    version above holding by less than the file's 0.001 is ready though both show the same number."""
    a = add_book(world, 1)
    rows = {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}
    real = cb.sharpe
    calls = []

    def near(r):                                       # the version's Sharpe 1.0004, holding's 1.0001: both show 1.0
        calls.append(1)
        return 1.0004 if len(calls) % 2 == 1 else 1.0001
    monkeypatch.setattr(cb, "sharpe", near)
    m = up.measure({a: 1.0}, rows)
    monkeypatch.setattr(cb, "sharpe", real)
    assert m["this version"]["sharpe"] == m[up.HOLDING]["sharpe"] == 1.0 and m["ready"] is True and m["above_0"] is True
    assert ft.bar_met(m) is True


def test_a_changed_record_builds_the_next_version_and_a_rerun_with_the_same_content_does_not(world):
    """Step 10 (2026-12-05, the operator's go): the same candidates and rules, but a candidate's common record changed
    (its daily chart file, or step 5's answer on it): the portfolio is built again, and is a new version, which says why, when what it holds differs. A rerun writing the same days and
    the same answer (a new gzip file, a new time in the result) builds nothing."""
    a, b = add_book(world, 1), add_book(world, 2)
    first, _ = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / first / "portfolio.json").read_text())
    assert set(p["records_sha256"]) == {a, b} and p["built_because"][0] == "the list of candidates"
    rid = a.split("__")[1]
    res = world["root"] / "orchestration" / "common_record" / "x_run" / f"{rid}.json"
    f = world["root"] / "04_backtest" / "x_run" / "common" / "backtests" / rid / "chart_bars.csv.gz"
    import gzip
    raw = gzip.decompress(f.read_bytes())
    f.write_bytes(gzip.compress(raw, mtime=12345))                     # the same content, another gzip header
    res.write_text(json.dumps({"step5": {"status": "confirmed"}, "made_utc": "later"}))
    assert up.update(world["data"])[0] is None                         # the same content: nothing written
    rows = pd.read_csv(f)
    rows.loc[rows.index[-1], "value"] *= 1.01                          # one day's value changed
    rows.to_csv(f, index=False)
    second, said = up.update(world["data"])
    assert second is None and said.startswith(f"the records of 1 candidates: {a} changed; the same strategies")
    res.write_text(json.dumps({"step5": {"status": "inconclusive"}}))  # step 5's answer changed: the strategy leaves
    third, _ = up.update(world["data"])
    assert third == "v4"
    p = json.loads((world["func"] / "portfolios" / third / "portfolio.json").read_text())
    assert p["built_because"] == [f"the records of 1 candidates: {a}"] and [x["key"] for x in p["books"]] == [b]


def test_a_version_without_record_sha256_counts_as_changed(world):
    """A version built before 2026-12-05 kept no sha256 of its records: the next update builds the portfolio again, once."""
    k = add_book(world, 1)
    first, _ = up.update(world["data"])
    f = world["func"] / "portfolios" / first / "portfolio.json"
    p = json.loads(f.read_text()); del p["records_sha256"]; f.write_text(json.dumps(p))
    second, said = up.update(world["data"])
    assert second is None and said.startswith("the records (the last version kept none) changed; the same strategies")
    assert "no new version" in up.update(world["data"])[1]


def test_a_strategy_the_live_bot_could_not_trade_does_not_enter(world, monkeypatch):
    """common/path_to_live.md, test 1: refused before the build, named with its reason in the version."""
    a, b = add_book(world, 1), add_book(world, 2)
    monkeypatch.setattr(up, "enter", lambda keys, rows: ([k for k in keys if k != a], {a: "needs 1880 days of history, X has 1300"}))
    name, _ = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / name / "portfolio.json").read_text())
    assert p["candidates"] == [b] and [x["key"] for x in p["books"]] == [b]
    assert f"not tradable live (needs 1880 days of history, X has 1300): {a}" in p["left_out"]


def test_a_version_writes_its_sizing_factors(world):
    """common/sizing.md (topic 66, 2026-12-07): each version built writes its coin factors, correlation factor and max
    drawdown factor, measured on its own books' common records."""
    a = add_book(world, 1)
    name, _ = up.update(world["data"])
    s = json.loads((world["func"] / "portfolios" / name / "sizing.json").read_text())
    assert s["version"] == name and s["measured_on"] == "active days"
    assert set(s) >= {"coin_factor", "default_coin_factor", "correlation_factor", "max_drawdown_factor", "accepted_fall"}
    assert s["max_drawdown_factor"] > 0 and all(v > 0 for v in s["coin_factor"].values())


def test_the_final_test_of_several_versions_named_before_uses_the_group_once(world):
    """2026-12-18: several versions named before the run, one test of the group: one record written first, each
    strategy run once, each version reported apart; the group then used for any other version."""
    add_book(world, 1); add_book(world, 2)
    a, _ = up.update(world["data"])
    add_book(world, 3)
    b, _ = up.update(world["data"])
    for v in (a, b):
        assert json.loads((world["func"] / "portfolios" / v / "measures.json").read_text())["ready"] is True
    seen, ran = [], []
    run = fake_run_book(world, seen)
    rec = ft.final_test_versions([a, b], "python3", run_book=lambda r, *x, **k: ran.append(r["key"]) or run(r, *x, **k))
    assert set(seen) == {"started"} and len(ran) == len(set(ran))           # written first; each strategy once
    saved = json.loads(ft.mark().read_text())
    assert saved["status"] == "done" and saved["versions"] == [a, b]
    keys = {k for v in (a, b) for k in saved["by_version"][v]["books"]}
    assert set(ran) == keys
    for v in (a, b):
        assert saved["by_version"][v]["result"]["this version"]["coins"] == COINS
        assert (world["func"] / "final_tests" / ft.group() / v / "report.md").exists()
        m = json.loads((world["func"] / "portfolios" / v / "measures.json").read_text())["final_test"]
        assert m["tested_with"] == [x for x in (a, b) if x != v]
    idx = (world["func"] / "portfolios" / "INDEX.md").read_text()
    assert idx.count(f"| {ft.group()}: ") == 2
    with pytest.raises(SystemExit, match="already made"):
        ft.final_test(a, "python3", run_book=fake_run_book(world, []))


def test_a_several_version_test_stopped_before_any_result_resumes_only_unchanged(world):
    add_book(world, 1); add_book(world, 2)
    a, _ = up.update(world["data"])
    add_book(world, 3)
    b, _ = up.update(world["data"])

    def stop(*x, **k):
        raise KeyboardInterrupt
    with pytest.raises(KeyboardInterrupt):
        ft.final_test_versions([a, b], "python3", run_book=stop, expected="E")
    with pytest.raises(SystemExit, match="already made"):
        ft.final_test_versions([a, b], "python3", run_book=fake_run_book(world, []), expected="E")
    with pytest.raises(SystemExit, match="--resume needs"):
        ft.final_test_versions([a, b], "python3", run_book=fake_run_book(world, []), expected="other", resume=True)
    rec = ft.final_test_versions([a, b], "python3", run_book=fake_run_book(world, []), expected="E", resume=True)
    saved = json.loads(ft.mark().read_text())
    assert saved["status"] == "done" and len(saved["resumed_utc"]) == 1 and "result" in saved["by_version"][a]
    with pytest.raises(SystemExit, match="--resume needs"):
        ft.final_test_versions([a, b], "python3", run_book=fake_run_book(world, []), expected="E", resume=True)


def test_the_rules_in_force_become_distinct_bets_and_step_10_builds_by_them(world, monkeypatch):
    """2026-12-20 (the operator): the set in force is "distinct_bets". From a version of brief order, the change of the
    rules builds the next version, by the largest set and equal risk contribution, and says so."""
    add_book(world, 1); add_book(world, 2)
    a, _ = up.update(world["data"])                                          # by brief order (the fixture)
    monkeypatch.setattr(up, "IN_FORCE", "distinct_bets"); monkeypatch.setattr(up, "RULES", up.RULE_SETS["distinct_bets"])
    b, m = up.update(world["data"])
    assert b != a
    p = json.loads((world["func"] / "portfolios" / b / "portfolio.json").read_text())
    assert p["rules"] == up.RULE_SETS["distinct_bets"] and p["rule_set"] == "distinct_bets"
    assert "the rules" in p["built_because"]
    assert abs(sum(x["weight"] for x in p["books"]) - 1) < 1e-3                # equal risk: the weights add up to 1
    assert up.judge_rule_of(p) == ("distinct_bets", None)
    assert up.update(world["data"])[0] is None                                # nothing changed: nothing written
