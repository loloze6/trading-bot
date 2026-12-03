"""ideas_similarities_check on books whose answer is known by construction (no backtest, no model call)."""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ideas_similarities_check as pb  # noqa: E402
import book_returns as br  # noqa: E402

rng = np.random.default_rng(7)
DAYS = pd.date_range("2020-01-01", periods=800, freq="D", tz="UTC")


def s(values, index=DAYS):
    return pd.Series(values, index=index)


def test_a_copy_is_fully_explained_on_the_same_period():
    x = s(rng.normal(0, 0.01, len(DAYS)))
    c = pb.compare(x, x, 24)
    assert c["comparable"] and c["share_explained"] == pytest.approx(1.0) and c["who_leads"] == "same period"
    assert c["direction"] == "+" and c["what_is_left"] == pytest.approx(0.0, abs=1e-12)


def test_the_same_book_one_period_later_reads_behind_and_one_earlier_reads_ahead():
    x = rng.normal(0, 0.01, len(DAYS) + 1)
    other = s(x[1:])                       # other[t] = x[t+1]: the other acts one period before the new book
    new = s(x[:-1])                        # new[t] = x[t]
    c = pb.compare(new, other, 24)         # new[t] = other[t-1]: the new book one period behind
    assert c["who_leads"] == "new one period behind" and c["share_explained"] == pytest.approx(1.0)
    c = pb.compare(other, new, 24)
    assert c["who_leads"] == "new one period ahead" and c["share_explained"] == pytest.approx(1.0)


def test_the_opposite_book_is_the_same_effect_with_direction_minus():
    x = s(rng.normal(0, 0.01, len(DAYS)))
    c = pb.compare(-x + 0.001, x, 24)
    assert c["share_explained"] == pytest.approx(1.0) and c["direction"] == "-"
    assert c["what_is_left"] == pytest.approx(0.001)


def test_noise_explains_about_nothing_and_what_is_left_is_the_mean():
    a = s(rng.normal(0.002, 0.01, len(DAYS)))
    b = s(rng.normal(0, 0.01, len(DAYS)))
    c = pb.compare(a, b, 24)
    assert c["share_explained"] < 0.02 and c["what_is_left"] == pytest.approx(a.mean(), abs=5e-4) and c["what_is_left_t"] > 3


def test_under_one_year_in_common_is_not_comparable_and_only_common_periods_count():
    a = s(rng.normal(0, 0.01, len(DAYS)))
    b = a.iloc[:300]                                        # 300 days in common
    c = pb.compare(a, b, 24)
    assert not c["comparable"] and c["window_in_common"]["periods"] == 300
    new = a.copy(); new.iloc[400:] = rng.normal(0, 0.5, len(DAYS) - 400)      # wild returns the other book never ran
    c = pb.compare(new, a.iloc[:400], 24)
    assert c["comparable"] and c["share_explained"] == pytest.approx(1.0)   # only the 400 periods in common count


def test_hours_set_the_span():
    hours = pd.date_range("2020-01-01", periods=24 * 200, freq="h", tz="UTC")   # 200 days of hourly periods
    x = pd.Series(rng.normal(0, 0.01, len(hours)), index=hours)
    assert not pb.compare(x, x, 1)["comparable"]


def test_the_comparison_timeframe_is_the_larger_bar():
    assert pb.larger("1h", "1h") == "1h" and pb.larger("1h", "4h") == "4h" and pb.larger("4h", "1d") == "1d"
    assert br.timeframes_from("1h") == ["1h", "4h", "1d"] and br.timeframes_from("1d") == ["1d"]


def write_window(path, ts, close, value):
    path.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"timestamp": ts.strftime("%Y-%m-%d %H:%M:%S+00:00"), "close": close,
                  "postRebalance_total_value": value}).to_csv(path / "bars.csv.gz", index=False)


def test_book_returns_per_period_inside_each_window(tmp_path):
    rec = tmp_path / "x_1h"
    ts = pd.date_range("2024-01-01", periods=48, freq="h", tz="UTC")
    value = 1000 * np.cumprod(np.full(48, 1.001))
    write_window(rec / "BTCUSD" / "w1", ts, np.full(48, 100.0), value)
    write_window(rec / "ETHUSD" / "w1", ts, np.full(48, 100.0), np.full(48, 1000.0))
    d = br.book_returns(rec, "1d")
    assert len(d) == 1                                          # two days in the window: one return between them
    assert d["book"].iloc[0] == pytest.approx((1.001 ** 24 - 1) / 2)   # each coin's day first, then their mean
    h = br.book_returns(rec, "1h")
    assert len(h) == 47 and h["book"].iloc[0] == pytest.approx(0.0005)


def test_a_record_that_is_not_paying_is_refused(tmp_path):
    with pytest.raises(SystemExit):
        pb.add(tmp_path / "x_1d", "nope_run", root=tmp_path / "register", steps=tmp_path)


def test_the_chart_file_stands_in_for_bars_that_are_not_on_this_machine(tmp_path):
    ts = pd.date_range("2024-01-01", periods=72, freq="h", tz="UTC")
    value = 1000 * np.cumprod(1 + rng.normal(0, 0.002, 72)); close = 100 * np.cumprod(1 + rng.normal(0, 0.01, 72))
    a = tmp_path / "a_1h"; write_window(a / "BTCUSD" / "w1", ts, close, value)
    b = tmp_path / "b_1h"; b.mkdir()
    pd.DataFrame({"coin": "BTCUSD", "window": "w1", "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S+00:00"), "close": close,
                  "forecast": 0.0, "position": 0.0, "value": value}).to_csv(b / "chart_bars.csv.gz", index=False)
    pd.testing.assert_frame_equal(br.book_returns(a, "4h"), br.book_returns(b, "4h"))


def make_book(steps, run, rid, s5, s6, value):
    rec = steps / "04_backtest" / run / "backtests" / rid
    ts = pd.date_range("2020-01-01", periods=len(value), freq="D", tz="UTC")
    write_window(rec / "BTCUSD" / "w1", ts, np.full(len(value), 100.0), value)
    (rec / "BTCUSD" / "w1" / "manifest.json").write_text(json.dumps({"git_sha": "abc", "created_utc": "2026-11-22T00:00:00"}))
    for step, folder, st in ((5, "05_verification/{}/verdicts", s5), (6, "06_profitability/{}/checks", s6)):
        d = steps / folder.format(run) / rid; d.mkdir(parents=True, exist_ok=True)
        (d / "result.json").write_text(json.dumps({"status": st}))
    return rec


def test_confirmed_books_are_compared_with_the_paying_books_and_a_repair_with_its_parent(tmp_path):
    """Operator, 2026-11-22: the register holds paying and confirmed books; a book's nearest relative is a paying book; a
    repair (line 7.d's idea) is also compared with the idea it repairs; a paying book is not compared with confirmed ones."""
    steps, reg = tmp_path / "steps", tmp_path / "register"
    n = 500; x, y = rng.normal(0, 0.01, n), rng.normal(0, 0.01, n)
    curve = lambda r: 1000 * np.cumprod(1 + r)
    run = "t_run"
    pb.add(make_book(steps, run, "p-01_pay_1d", "confirmed", "profitable enough", curve(x)), run, root=reg, steps=steps)
    pb.add(make_book(steps, run, "c-01_real_1d", "confirmed", "not profitable enough", curve(y)), run, root=reg, steps=steps)
    pb.add(make_book(steps, run, "c-01_real.d1_repair_1d", "confirmed", "not profitable enough", curve(0.9 * y + 0.1 * x)), run, root=reg, steps=steps)
    with pytest.raises(SystemExit):
        pb.add(make_book(steps, run, "q-01_unclear_1d", "inconclusive", "not profitable enough", curve(x)), run, root=reg, steps=steps)
    kinds = {r["id"]: r["kind"] for r in pb.books(reg)}
    assert kinds == {"p-01_pay_1d": "paying", "c-01_real_1d": "confirmed", "c-01_real.d1_repair_1d": "confirmed"}
    assert (reg / "returns" / "t_run__p-01_pay_1d.csv.gz").exists() and (reg / "returns" / "t_run__c-01_real_1d.csv.gz").exists()   # every book's returns in one place, committed (operator, 2026-12-02)
    p = pb.comparison("t_run__p-01_pay_1d", reg)
    assert [o["other"]["id"] for o in p["others"]] == [] and p["parent"] is None        # paying books compare with paying books only
    r = pb.comparison("t_run__c-01_real.d1_repair_1d", reg)
    assert sorted(o["other"]["id"] for o in r["others"]) == ["c-01_real_1d", "p-01_pay_1d"]
    assert r["nearest_relative"]["other"]["id"] == "p-01_pay_1d"                      # the nearest relative is a paying book
    assert r["parent"]["other"]["id"] == "c-01_real_1d" and r["parent"]["share_explained"] > 0.9   # it kept its parent's idea


def write_plan(steps, run, rid, regime, config):
    """A plan (with or without its `Regime:` line) and the config the record ran on."""
    plans = steps / "03_test_plan" / run / "plans"; plans.mkdir(parents=True, exist_ok=True)
    (plans / f"{rid}.md").write_text("---\nidea: x\n---\n" + (f"Regime: {regime} (the idea): no position outside it\n" if regime else ""))
    rec = steps / "04_backtest" / run / "backtests" / rid
    (rec / "config.json").write_text(json.dumps(config))
    (rec / "run.md").write_text(f"# Backtest of {rid}\n\n- Plan: `../../../../03_test_plan/{run}/plans/{rid}.md`\n")


def test_a_result_of_another_regime_is_not_a_book_and_leaves_the_register_by_rule(tmp_path):
    """Operator, 2026-12-01 (common/regime.md, "A result of the regime in force"): the register reads one generation. A
    book whose idea names a regime and whose config was built by another rule (the market profile) is not added, and
    one already in the register leaves it at `--all` with its comparison and returns; a book naming no regime, or built
    by the method in force, stays as it was."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("mtp", pb.STEPS / "03_test_plan/helper/make_test_plan.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    steps, reg = tmp_path / "steps", tmp_path / "register"
    curve = lambda: 1000 * np.cumprod(1 + rng.normal(0, 0.01, 500))
    old_cfg = {"regime_detector": {"components": [{"id": "profile_trend", "class": "strategies.strategy_components.PriceEvolutionComponent",
                                                   "params": {"period": 60, "scaling_factor": 1.0}}],
                                   "vetoes": [{"id": "profile_trend", "transforms": [{"op": "identity"}], "rules": [{"op": "lte", "value": 10}], "result": "chop"}]}}
    new_cfg = m.add_regime({"strategies": {"regimes": {"trending": {}}}}, "rising", "1d")
    run = "t_run"
    for rid, regime, cfg in (("a-01_every_1d", None, {}), ("b-01_new_1d", "rising", new_cfg), ("c-01_old_1d", "rising", old_cfg)):
        make_book(steps, run, rid, "confirmed", "profitable enough", curve())
        write_plan(steps, run, rid, regime, cfg)
    assert [pb.of_regime_in_force(run, r, steps) for r in ("a-01_every_1d", "b-01_new_1d", "c-01_old_1d")] == [True, True, False]
    for rid in ("a-01_every_1d", "b-01_new_1d"):
        pb.add(steps / "04_backtest" / run / "backtests" / rid, run, root=reg, steps=steps)
    with pytest.raises(SystemExit):                                       # not added: another regime's result
        pb.add(steps / "04_backtest" / run / "backtests" / "c-01_old_1d", run, root=reg, steps=steps)
    # a register filled before the rule: the old book is there; --all's rule makes it leave, and only it
    rows = pb.books(reg); old = {**rows[0], "key": f"{run}__c-01_old_1d", "id": "c-01_old_1d"}
    pb.write_books(rows + [old], reg)
    pb.write_returns(steps / "04_backtest" / run / "backtests" / "c-01_old_1d", "1d", reg / "returns" / f"{old['key']}.csv.gz")
    for r in pb.books(reg):
        pb.write_comparison(r["key"], reg)
    before = {f.name: f.read_bytes() for f in (reg / "returns").glob("*.gz")}
    assert pb.leave_by_rule(reg, steps) == [old["key"]]
    assert [r["id"] for r in pb.books(reg)] == ["a-01_every_1d", "b-01_new_1d"]
    assert not (reg / "comparisons" / f"{old['key']}.json").exists() and not (reg / "returns" / f"{old['key']}.csv.gz").exists()
    assert {f.name: f.read_bytes() for f in (reg / "returns").glob("*.gz")} == {k: v for k, v in before.items() if not k.startswith(old["key"])}
    assert (steps / "04_backtest" / run / "backtests" / "c-01_old_1d" / "config.json").exists()   # the run's files stay
    assert pb.leave_by_rule(reg, steps) == []                             # the rule applied twice changes nothing


def test_the_matrix_holds_every_pair_of_paying_books_with_similar_books_together(tmp_path):
    """Operator, 2026-11-22 (topic 44): every paying book and its similarity to every other; a family shows as a block."""
    steps, reg = tmp_path / "steps", tmp_path / "register"
    n = 500; a, b = rng.normal(0, 0.01, n), rng.normal(0, 0.01, n)
    curve = lambda r: 1000 * np.cumprod(1 + r)
    run = "m_run"
    for rid, r in (("a1_x_1d", a), ("b1_y_1d", b), ("a2_x-copy_1d", a + rng.normal(0, 0.001, n)), ("c1_real_1d", b)):
        kind = ("confirmed", "not profitable enough") if rid.startswith("c1") else ("confirmed", "profitable enough")
        pb.add(make_book(steps, run, rid, *kind, curve(r)), run, root=reg, steps=steps)
    for r in pb.books(reg):
        pb.write_comparison(r["key"], reg)
    pb.write_summary(reg)
    order, cell = pb.matrix(reg)
    ids = [r["id"] for r in order]
    assert ids == ["a1_x_1d", "a2_x-copy_1d", "b1_y_1d"]                 # paying books only; the copy next to its original
    assert cell[("m_run__a1_x_1d", "m_run__a2_x-copy_1d")]["share_explained"] > 0.95
    text = (reg / "MATRIX.md").read_text(encoding="utf-8"); csv = (reg / "matrix.csv").read_text(encoding="utf-8").splitlines()
    assert "| **1** | · |" in text and len(csv) == 1 + 3 * 2                   # header and every ordered pair


def test_periods_are_utc_seconds_whatever_unit_pandas_stores():
    """Night 5: pandas 3 stores times in microseconds; the periods must still be seconds (and read back the same)."""
    t = pd.Series(pd.to_datetime(["2022-01-02 00:00", "2022-01-02 01:00"], utc=True))
    for unit in ("ns", "us", "s"):
        s = pb.utc_seconds(t.astype(f"datetime64[{unit}, UTC]"))
        assert list(s) == [1641081600, 1641085200]
        assert list(pd.to_datetime(s, unit="s", utc=True)) == list(t)


def test_a_repair_finds_its_parent_in_either_id_convention():
    """Topic 46: a repair written with a short id (lineage code and its own name) finds the same parent book as one
    written with every ancestor's name; another bar or another run is not its parent."""
    parent = {"run": "r_run", "bar": "1d", "id": "011-01_weekend.b2_more-coins_1d"}
    for repair in ("011-01_weekend.b2_more-coins.d1_in-volatility_1d", "011-01.b2.d1_in-volatility_1d"):
        me = {"run": "r_run", "bar": "1d", "id": repair}
        assert pb.parent_of(repair) == ("011-01.b2", "1d") and pb.is_parent(parent, me)
        assert not pb.is_parent(dict(parent, bar="1h"), me) and not pb.is_parent(dict(parent, run="o_run"), me)
    assert pb.parent_of("011-01.b2.g1_pattern_1d") is None                  # not a repair (line 7.g)


def test_the_held_books_are_the_paying_books_and_the_portfolios(tmp_path):
    import json
    import ideas_similarities_check as ISC
    (tmp_path / "held.json").write_text(json.dumps({"keys": ["r__b_1d"]}))
    held = ISC.held_keys(tmp_path)
    assert held == {"r__b_1d"}
    assert ISC.is_held({"key": "r__a_1d", "kind": "paying"}, held)
    assert ISC.is_held({"key": "r__b_1d", "kind": "confirmed"}, held)
    assert not ISC.is_held({"key": "r__c_1d", "kind": "confirmed"}, held)
    assert ISC.held_keys(tmp_path / "none") == set()


def test_the_regime_map_places_each_paying_specialist_by_regime_and_side(tmp_path):
    """Next steps 1q and 1t (2026-11-25): per regime and side, the paying books whose idea names a regime
    holding it; a "both" book on each side; the others counted by side as acting in every regime; confirmed books that
    do not pay are left out."""
    reg = tmp_path / "register"; reg.mkdir()
    rows = [("r_run", "001-01_fall-rebounds_1d", "paying", "falling agitated", "long"), ("r_run", "002-01_breaks-continue_1d", "paying", "rising", "both"),
            ("r_run", "003-01_always_1d", "paying", None, "short"), ("r_run", "004-01_real-not-paying_1d", "confirmed", "choppy", "long")]
    (reg / "books.json").write_text(json.dumps([{"key": f"{r}__{i}", "run": r, "id": i, "kind": k, "side": sd} for r, i, k, _, sd in rows]))
    for r, i, k, p, _ in rows:
        plans = tmp_path / "03_test_plan" / r / "plans"; plans.mkdir(parents=True, exist_ok=True)
        (plans / f"{i}.md").write_text("---\nidea: x\n---\n" + (f"Regime: {p} (the idea): no position outside it, by step 3's code\n" if p else ""))
    pb.write_regime_map(reg, steps=tmp_path)
    t = (reg / "REGIME_MAP.md").read_text()
    cell = {(l.split("|")[1].strip(), l.split("|")[2].strip()): l.split("|")[3].strip() for l in t.splitlines() if l.startswith("| ") and "Regime" not in l}
    assert cell[("falling agitated", "long")] == "1" and cell[("falling agitated", "short")] == "0"
    assert cell[("rising calm", "long")] == cell[("rising calm", "short")] == cell[("rising agitated", "short")] == "1"
    assert sum(int(v) for v in cell.values()) == 5 and "real not paying" not in t
    assert "acting in every regime (their idea names none): 0 long, 1 short, 0 on both sides." in t


def test_a_book_s_side_from_its_positions(tmp_path):
    rec = tmp_path / "x_1d"; rec.mkdir()
    pd.DataFrame({"position": [0.0, 0.5, 0.4] + [0.3] * 17 + [-0.1]}).to_csv(rec / "chart_bars.csv.gz", index=False)
    assert pb.book_side(rec) == "long"                           # 20 of 21 days long: 95 %
    pd.DataFrame({"position": [0.5, -0.5, 0.0]}).to_csv(rec / "chart_bars.csv.gz", index=False)
    assert pb.book_side(rec) == "both"
    pd.DataFrame({"position": [-0.2, -0.3]}).to_csv(rec / "chart_bars.csv.gz", index=False)
    assert pb.book_side(rec) == "short"
    assert pb.book_side(tmp_path / "none_1d") is None


def test_files_of_no_book_leave_the_register(tmp_path):
    """The register keeps the files of its books only (2026-12-03, runs/REGISTER_RETURNS_IN_GIT_RUN.md: 6 comparisons
    were left by books that left before the rule): a comparison or returns file of a key that is no book is removed."""
    reg = tmp_path / "register"
    (reg / "comparisons").mkdir(parents=True); (reg / "returns").mkdir()
    pb.write_books([{"key": "r__a.g1_x_1d", "run": "r", "id": "a.g1_x_1d", "bar": "1d", "coins": [], "git_sha": "", "made_utc": ""}], reg)
    keep = [reg / "comparisons" / "r__a.g1_x_1d.json", reg / "comparisons" / "r__a.g1_x_1d.md", reg / "returns" / "r__a.g1_x_1d.csv.gz"]
    gone = [reg / "comparisons" / "r__b_1d.json", reg / "comparisons" / "r__b_1d.md", reg / "returns" / "r__b_1d.csv.gz"]
    for f in keep + gone:
        f.write_text("x")
    assert sorted(pb.no_book_files(reg)) == sorted(gone)
    assert all(f.exists() for f in keep) and not any(f.exists() for f in gone)
