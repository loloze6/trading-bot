import coins

# the portfolio group of the draw of 2026-11-26 (coins.md): the checks of 2026-11-27 below are made on it
PORTFOLIO_20261126 = ["BTC", "LTC", "XRP", "BCH", "ETH", "ADA", "ATOM", "ALGO", "TRX", "DOT", "AVAX", "NEAR", "SUI",
                      "ZEC", "XMR", "CRV", "AAVE", "INJ", "LDO", "ONDO", "FIL", "GRT", "TAO", "DOGE", "PEPE"]


def test_groups_split_the_universe():
    port, univ = coins.portfolio_group(), [c for v in coins.CATEGORIES.values() for c in v]
    assert len(univ) == 39 and len(coins.FINAL) == 4 and len(port) == 35
    assert not set(port) & set(coins.FINAL) and set(port) | set(coins.FINAL) == set(univ)
    assert all(sum(c in v for c in coins.FINAL) <= 1 for v in coins.CATEGORIES.values())   # at most one per category


def test_the_final_draws_are_reproduced_from_their_seeds():
    """coins.md, "The final draw": the rule gives each draw's group from its seed and its eligible coins."""
    assert coins.final_draw(20261126, coins.DRAWS[20261126]) == ["XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"]
    assert coins.final_draw(20261218, coins.DRAWS[20261218]) == coins.FINAL == ["ICP", "CVX", "QNT", "MANA"]
    used = coins.final_draw(20261126, coins.DRAWS[20261126])
    assert set(used) <= set(coins.portfolio_group())            # rule 6: the used final coins joined the portfolio group
    eligible = {c for v in coins.DRAWS[20261218].values() for c in v}
    assert not eligible & set(PORTFOLIO_20261126 + used)        # drawn among coins in no group before the draw
    assert list(coins.DRAWS[20261218]) == list(coins.CATEGORIES)   # the categories in the table's order


def test_research_draw_is_fixed_by_the_run_name_and_takes_one_coin_per_category_that_has_a_drawable_one():
    pool = [c for c in PORTFOLIO_20261126 if c not in ("TAO", "PEPE", "SUI")]      # AI has no drawable coin
    a = coins.research_draw("night10_example_run", pool)
    assert a == coins.research_draw("night10_example_run", pool) and len(a) == coins.RESEARCH_SIZE == 12 == len(set(a))
    assert set(a) <= set(pool) and not set(a) & set(coins.FINAL)
    assert all(any(c in v for c in a) for k, v in coins.CATEGORIES.items() if any(c in pool for c in v))
    assert "DOGE" in a                                   # the only drawable meme coin is in every draw
    assert coins.research_draw("another_run", pool) != a


def test_a_coins_first_90_days_are_not_usable():
    d = coins.first_usable_day("SUI")
    assert not coins.usable("SUI", d.replace(day=1) if d.day > 1 else d - __import__("datetime").timedelta(days=1))
    assert coins.usable("SUI", d)


def test_a_hole_longer_than_a_day_leaves_the_window_out():
    import datetime as dt, json
    days = [dt.date(2022, 1, 1) + dt.timedelta(days=i) for i in range(-120, 120) if i not in (10, 50, 51)]
    assert coins.longest_hole(days, "2022-01-01", "2022-04-30") == 2
    assert coins.longest_hole(days, "2022-01-01", "2022-02-15") == 1            # one missing day: ignored
    assert coins.left_out("BTC", "2022-01-01", "2022-02-15", days=days) is None
    assert coins.left_out("BTC", "2022-01-01", "2022-04-30", days=days) == "a hole of 2 days"
    assert coins.longest_hole(days, "2022-04-01", "2022-05-10") == 10           # stopped before the window's end
    assert coins.left_out("SUI", "2023-01-01", "2023-04-30") == "the coin's first 90 days"


def test_the_real_files_holes_in_the_research_windows():
    """XRP misses 2 days in May 2022 (its file): left out of that window only."""
    import json
    wins = json.loads(coins.WINDOWS.read_text())
    out = [w["label"] for w in wins if coins.left_out("XRP", w["test"]["start"], w["test"]["end"])]
    assert out == ["2016-01", "2016-05", "2016-09", "2017-01", "2017-05", "2022-05"]   # its first 90 days, the hole


YEAR2 = 790 * 86400          # a test's warm-up: the size the regime detector asks on daily bars


def test_a_history_shorter_than_the_warm_up_leaves_the_window_out():
    import datetime as dt, json
    days = [dt.date(2020, 1, 1) + dt.timedelta(days=i) for i in range(1500)]
    assert coins.warmup_start("2022-03-01", YEAR2) == dt.date(2020, 1, 1)         # 790 days before
    why = "the coin's history is shorter than the plan's warm-up: 790 days asked"
    assert coins.left_out("X", "2022-02-28", "2022-03-31", days=days, warmup_seconds=YEAR2) == why     # one day short
    assert coins.left_out("X", "2022-03-01", "2022-03-31", days=days, warmup_seconds=YEAR2) is None    # covered exactly
    assert coins.left_out("X", "2020-02-01", "2020-03-31", days=days, warmup_seconds=YEAR2) == "the coin's first 90 days"
    assert coins.left_out("X", "2022-03-01", "2022-03-31", days=days) is None      # no warm-up asked: the 90 days only
    assert coins.warmup_days(3600 * 30) == 2                                      # hourly bars: days rounded up


def test_the_drawable_coins_on_the_real_files():
    """data_use.md, 1.3, counted on 2026-11-27: 19 of the 25 portfolio coins, none in AI."""
    import json
    wins = json.loads(coins.WINDOWS.read_text())
    assert len(coins.check_half(wins)) == 14 and coins.draw_need(wins) == 7
    counts = coins.testable_counts(YEAR2, wins, PORTFOLIO_20261126)
    ok = coins.drawable(counts, coins.draw_need(wins))
    assert sorted(set(counts) - set(ok)) == ["LDO", "NEAR", "ONDO", "PEPE", "SUI", "TAO"]
    assert counts["TAO"] == 0 and counts["AVAX"] == 7 and counts["BTC"] == 14
    # 331 counted in calendar days; 329 in bars (topic 62, 2026-12-04): LTC's file holds 614 and 735 days before
    # w1 and w2 (holes in its early years), fewer than the 790 bars the wrapper loads
    assert sum(len(coins.testable(c, YEAR2, wins)) for c in PORTFOLIO_20261126) == 329


def test_a_run_s_data_use(monkeypatch):
    monkeypatch.setattr(coins, "detector_warmup", lambda python: YEAR2)
    monkeypatch.setattr(coins, "portfolio_group", lambda: PORTFOLIO_20261126)       # the count of 2026-11-27
    du = coins.new_data_use("night10_example_run", "py")
    assert du["version"] == 2 and du["windows"] == "04_backtest/windows/research_2016.json"
    assert du["draw"]["warmup_days"] == 790 and du["draw"]["check_windows"] == 14 and du["draw"]["needed"] == 7
    ok = [c for c, n in du["draw"]["testable"].items() if n >= 7]
    assert len(ok) == 19 and du["research_coins"] == coins.research_draw("night10_example_run", ok)
    assert coins.data_use_file("x_run") == coins.STEPS / "orchestration" / "loop" / "x_run" / "data_use.json"
    assert coins.data_use("no_such_test_run") is None


def test_the_warm_up_is_counted_in_bars_past_a_hole():
    """Topic 62: the wrapper loads the warm-up's bars, reaching back past a hole; a coin whose file holds fewer days
    before the window than those bars is left out, even when its first day is early enough in calendar days."""
    import datetime as dt, json
    days = [dt.date(2020, 1, 1) + dt.timedelta(days=i) for i in range(400) if not 100 <= i < 110]
    start = dt.date(2020, 1, 1) + dt.timedelta(days=300)
    assert coins.left_out("X", start, start, days=days, warmup_seconds=290 * 86400) is None
    assert "warm-up: 295 days" in coins.left_out("X", start, start, days=days, warmup_seconds=295 * 86400)


def test_a_plan_on_hourly_bars_needs_its_hourly_file_to_cover_the_warm_up_and_the_window(tmp_path):
    """Fix 4 (runs/COIN_CHOICE_REPLAY_RUN.md): the daily file covers the window, the hourly file holds too few hours
    before it, or stops inside it: left out, before the engine runs."""
    import datetime as dt, json
    days = [dt.date(2020, 1, 1) + dt.timedelta(days=i) for i in range(900)]
    (tmp_path / "kraken_XUSD_1d.csv").write_text("timestamp,close\n" + "".join(f"{d} 00:00:00,1\n" for d in days))
    hours = [dt.datetime(2021, 1, 1) + dt.timedelta(hours=i) for i in range(24 * 400)]     # 2021-01-01 to 2022-02-04
    (tmp_path / "kraken_XUSD_1h.csv").write_text("timestamp,close\n" + "".join(f"{h},1\n" for h in hours))
    bars = coins.bar_periods("X", "1h", tmp_path)
    w = 100 * 86400                                                                   # 2,400 hourly bars
    assert coins.left_out("X", "2021-03-01", "2021-03-31", tmp_path, days, w) is None  # the daily rule alone
    why = coins.left_out("X", "2021-03-01", "2021-03-31", tmp_path, days, w, "1h", bars)
    assert why == "the coin's 1h history is shorter than the plan's warm-up: 2400 bars asked, 1416 before the window"
    assert coins.left_out("X", "2021-06-01", "2021-06-30", tmp_path, days, w, "1h", bars) is None
    assert coins.left_out("X", "2022-01-15", "2022-03-31", tmp_path, days, w, "1h", bars) == "a hole of 55 days in its 1h file"
    assert coins.left_out("X", "2021-06-01", "2021-06-30", tmp_path, days, w, "1d") is None           # a daily plan: unchanged
    assert coins.left_out("Y", "2021-06-01", "2021-06-30", tmp_path, days, w, "1h", None) == "no file for its 1h bars"
    assert coins.bar_file("X", "4h", tmp_path).name == "kraken_XUSD_1h.csv"            # built from the hourly file


def test_the_drawable_coins_of_the_portfolio_group_of_2026_12_18():
    """The 35 coins at today's warm-up (475 days): 31 drawable; ONDO, PEPE, SUI, TAO not (coins.md, the draw of
    2026-12-18)."""
    import json
    wins = json.loads(coins.WINDOWS.read_text())
    counts = coins.testable_counts(475 * 86400, wins)
    assert len(counts) == 35 and sorted(set(counts) - set(coins.drawable(counts, 7))) == ["ONDO", "PEPE", "SUI", "TAO"]


def test_the_latest_12_months_are_kept_out_of_every_research_window():
    import datetime as dt, json
    day = dt.date.fromisoformat
    assert coins.research_may_read("2026-08-31", day("2026-12-22"))                  # read before the rule
    assert not coins.research_may_read("2026-12-31", day("2027-12-31"))
    assert coins.research_may_read("2026-12-31", day("2028-01-01"))
    for f in coins.WINDOWS.parent.glob("*.json"):                                    # the files the research reads, today
        assert all(coins.research_may_read(w["test"]["end"]) for w in json.loads(f.read_text())), f.name
