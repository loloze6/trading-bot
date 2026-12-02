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
    return {"root": tmp_path, "days": days, "data": data, "close": close, "reg": reg, "func": func}


def chart(w, records, run, rid, value, coins=COINS):
    """A hand-made chart file: long on every day, its value as given per coin."""
    d = w["root"] / "04_backtest" / run / records / "backtests" / rid; d.mkdir(parents=True, exist_ok=True)
    pd.concat([pd.DataFrame({"coin": c, "window": "w1", "timestamp": w["days"].strftime("%Y-%m-%d"), "close": w["close"][c],
                             "forecast": 0.0, "position": 0.5, "value": value(c)}) for c in coins]).to_csv(d / "chart_bars.csv.gz", index=False)


def add_book(w, n, kind="paying", common=True, value=None, rid=None, step5="confirmed"):
    """Register book n, with its common record unless common=False (`rid`: its plan id, by default its own idea;
    `step5`: step 5's answer on its common record)."""
    run, rid = "x_run", rid or f"{n:03d}-01_book-{n}_1d"
    rng = np.random.default_rng(100 + n)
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
    assert name is None and "that of v3" in why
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


def fake_run_book(w, seen):
    """In place of step 4: the book's chart file on the final coins, after checking the record was written first."""
    def run(r, python):
        rec = json.loads(ft.mark().read_text())
        seen.append(rec["status"])
        chart(w, ft.group(), r["run"], r["id"], lambda c: 1000 * np.cumprod(1 + 0.002 + 0.01 * np.random.default_rng(7).standard_normal(N)))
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
    assert saved["status"] == "done" and saved["version"] == "v4" and saved["go"] == rec["go"]
    assert saved["measures_expected"]["step 11 on the portfolio coins"]["this version"]["sharpe"] is not None
    m = json.loads((world["func"] / "portfolios" / "v4" / "measures.json").read_text())
    assert m["final_test"]["go"] == rec["go"] and m["final_test"]["this version"]["coins"] == COINS
    assert f"| {ft.group()}: " in (world["func"] / "portfolios" / "INDEX.md").read_text()

    with pytest.raises(SystemExit, match="already made"):    # once per final group
        ft.final_test("v4", "python3", run_book=fake_run_book(world, []))


def test_a_final_test_that_fails_still_uses_the_group(world):
    add_book(world, 1); add_book(world, 2)
    up.update(world["data"])
    def broken(r, python):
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


def test_a_candidate_must_earn_in_every_box_it_is_placed_in():
    """Rule 2 per box (the operator, 2026-12-02): earning on the pool of its boxes is not enough; one losing box keeps
    it out, with the box named."""
    def cell(k, p, s, ret, inb=True):
        return {"key": k, "regime": p, "box_side": s, "in_boxes": inb, "return": ret, "return_in_boxes": 0.001}
    books = [{"key": k, "run": "r", "id": k, "kind": "paying", "made_utc": f"2026-11-0{i}"} for i, k in enumerate("ab", 1)]
    cells = pd.DataFrame([cell("a", "rising calm", "long", 0.002), cell("a", "choppy calm", "long", 0.0005),
                          cell("b", "rising calm", "long", 0.004), cell("b", "falling calm", "long", -0.001),
                          cell("b", "falling calm", "short", -0.5, inb=False)])       # not placed there: not read
    w, boxes, crowd, log = cb.choose(books, cells, related=lambda *x: False, step5=lambda r: "confirmed")
    assert w == {"a": 1.0} and log == ["not admitted (does not earn in its box falling calm long -0.001): b"]


def test_the_volatility_of_a_day_reads_only_the_days_before_it():
    """Rule 5's risk factor: the standard deviation of the 365 days before the day, the day excluded; unknown under 90
    returns; a change on day d moves the volatility from day d+1 on, never on day d or before."""
    days = pd.date_range("2020-01-01", periods=800, freq="D")
    d = pd.Series(0.01 * np.random.default_rng(3).standard_normal(len(days)), index=days)
    v = cb.volatility(d)
    assert v.iloc[:90].isna().all() and not np.isnan(v.iloc[90])
    assert abs(v.iloc[500] - d.iloc[500 - 365:500].std()) < 1e-12
    e = d.copy(); e.iloc[500] = 0.5
    ve = cb.volatility(e)
    assert ve.iloc[:501].equals(v.iloc[:501]) and ve.iloc[501] > v.iloc[501]
    assert cb.RISK_DAYS == 365 and cb.RISK_MIN == 90                     # fixed before any result (the card, rule 5)


def test_the_risk_factor_equalises_risk_and_keeps_rule_5s_sum(world):
    """Two books, one twice as volatile as the other: on each day both are known, its factor is half the other's
    (each contributes the same risk at equal rule 5 weight) and the weights add up to rule 5's; before 90 days, factor 1."""
    rng = np.random.default_rng(11)
    calm = 0.01 * rng.standard_normal(N); wild = 2 * 0.01 * rng.standard_normal(N)
    a = add_book(world, 1, value=lambda c: 1000 * np.cumprod(1 + calm))
    b = add_book(world, 2, value=lambda c: 1000 * np.cumprod(1 + wild))
    rows = {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}
    w, F = up.applied({a: 0.5, b: 0.25}, rows, up.COMMON, risk=True)
    known = F.index[F.index >= F.index[0] + pd.Timedelta(days=200)]
    ratio = (F.loc[known, a] / F.loc[known, b])
    assert ((ratio > 1.6) & (ratio < 2.5)).all()                         # about twice: half the other's volatility
    assert np.allclose((w[a] + w[b]).loc[known], 0.75)
    assert (F.iloc[:90] == 1.0).all().all()                             # unknown volatility: rule 5's weight
    assert up.applied({a: 0.5}, rows, up.COMMON, risk=False) == ({a: 0.5}, None)


def test_a_version_is_built_with_the_risk_factor_and_an_older_one_is_measured_as_built(world):
    """Step 10 writes `weight_rule` and measures with the factor; a version without it (v1 to v7) keeps fixed weights."""
    a, b = add_book(world, 1), add_book(world, 2)
    name, m = up.update(world["data"])
    p = json.loads((world["func"] / "portfolios" / name / "portfolio.json").read_text())
    assert up.risk_of(p) and "risk_factor" in m["portfolio_coins"]["this version"]
    rows = {r["key"]: r for r in json.loads((world["reg"] / "books.json").read_text())}
    weights = {x["key"]: x["weight"] for x in p["books"]}
    assert m["portfolio_coins"]["this version"]["sharpe"] == up.measure(weights, rows, data=world["data"], risk=True)["this version"]["sharpe"]
    del p["weight_rule"]
    assert not up.risk_of(p)
