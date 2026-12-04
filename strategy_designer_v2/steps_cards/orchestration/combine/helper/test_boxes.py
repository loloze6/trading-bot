"""The box reader on hand-made records whose boxes are known."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boxes as bx  # noqa: E402


def make_data(tmp, n=1500):
    """One coin: 1,100 calm days drifting up slowly, then 400 days falling hard and swinging."""
    alt = lambda k, a: a * (-1.0) ** np.arange(k)                    # a steady swing, up one day, down the next
    r = np.r_[0.004 + alt(1100, 0.005), -0.006 + alt(n - 1100, 0.05)]
    days = pd.date_range("2019-01-01", periods=n, freq="D")
    pd.DataFrame({"timestamp": days.strftime("%Y-%m-%d"), "close": 100 * np.exp(np.cumsum(r))}).to_csv(tmp / "kraken_XUSD_1d.csv", index=False)
    return days


def test_a_book_long_only_in_the_falling_years_has_its_box_there(tmp_path):
    days = make_data(tmp_path)
    rec = tmp_path / "b_1d"; rec.mkdir()
    pos = np.where(np.arange(len(days)) >= 1160, 0.5, 0.0)          # long only once the coin is falling
    pd.DataFrame({"coin": "XUSD", "window": "w1", "timestamp": days.strftime("%Y-%m-%d"), "position": pos,
                  "value": 1000 + np.arange(len(days))}).to_csv(rec / "chart_bars.csv.gz", index=False)
    res = bx.read_book(rec, data=tmp_path)
    falling_long = [k for k in res["boxes"] if k[1] == "long"]
    assert falling_long and all(k[0].startswith("falling") for k in falling_long)
    assert all(k[1] == "long" for k in res["boxes"])
    best = max(res["cells"].items(), key=lambda kv: kv[1]["presence"])
    assert best[1]["times_market"] > 1.5                             # it chooses that market
    assert res["return_in_boxes"] > 0                                 # the value grows every day


def test_a_book_always_in_has_its_boxes_wherever_the_market_is(tmp_path):
    days = make_data(tmp_path)
    rec = tmp_path / "a_1d"; rec.mkdir()
    pd.DataFrame({"coin": "XUSD", "window": "w1", "timestamp": days.strftime("%Y-%m-%d"), "position": 0.3,
                  "value": 1000.0}).to_csv(rec / "chart_bars.csv.gz", index=False)
    res = bx.read_book(rec, data=tmp_path)
    for (p, s), v in res["cells"].items():
        if s == "long" and v["market"] > 0:
            assert abs(v["times_market"] - 1) < 1e-9                 # present exactly as often as the market
    assert abs(sum(v["presence"] for v in res["cells"].values()) - 1.0) < 1e-9


def test_entry_day_option_puts_the_entry_cost_in_the_box_opened(tmp_path):
    """Option under test (NIGHT_TEST_ENTRY_DAY_BOX_RUN.md): off, the day a position is opened (its cost) is in no box;
    on, it is in the box of the position opened. Default unchanged."""
    days = make_data(tmp_path)
    rec = tmp_path / "e_1d"; rec.mkdir()
    n = len(days)
    pos = np.where(np.arange(n) >= 1200, 0.5, 0.0)                  # opened at the close of day 1200
    value = np.where(np.arange(n) >= 1200, 999.0, 1000.0)            # the entry's cost charged that day, nothing after
    pd.DataFrame({"coin": "XUSD", "window": "w1", "timestamp": days.strftime("%Y-%m-%d"), "position": pos,
                  "value": value}).to_csv(rec / "chart_bars.csv.gz", index=False)
    off, on = bx.read_book(rec, data=tmp_path), bx.read_book(rec, data=tmp_path, entry_day=True)
    assert off["return_in_boxes"] == 0.0                              # the cost is outside every box
    assert on["days_held"] == off["days_held"] + 1 and on["return_in_boxes"] < 0
    assert {k: v["market"] for k, v in on["cells"].items()} == {k: v["market"] for k, v in off["cells"].items()}


def test_the_rows_are_unrounded_and_only_the_file_is_rounded(tmp_path):
    """NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md, fix (1): a decision reads the box's return unrounded; rounding to 5
    decimals is for the file (boxes.csv) only."""
    days = make_data(tmp_path)
    rec = tmp_path / "s_1d"; rec.mkdir()
    value = 1000 * (1 + 3.7e-6) ** np.arange(len(days))             # +0.037 bps a day: rounds to 0.0
    pd.DataFrame({"coin": "XUSD", "window": "w1", "timestamp": days.strftime("%Y-%m-%d"), "position": 0.3,
                  "value": value}).to_csv(rec / "chart_bars.csv.gz", index=False)
    t = bx.table([{"key": "s", "run": "r", "id": "s_1d"}], lambda r: rec, data=tmp_path)
    placed = t[t.in_boxes]
    assert len(placed) and (placed["return"] > 0).all() and (placed["return"] < 0.5e-5).all()
    shown = bx.for_file(t)
    assert (shown.loc[placed.index, "return"] == 0.0).all()          # the file shows 0.0
    assert (t.loc[placed.index, "return"] > 0).all()                  # the rows are untouched
    assert bx.shown(3.7e-6) == 0.0 and bx.shown(None) is None


def test_the_daily_regime_is_the_contracts_daily_calculation_at_each_close(tmp_path):
    """Fix (2): a coin's regime for the coin itself, at a day's close, is regime.bar_states at 1d on its daily file."""
    days = make_data(tmp_path)
    st = bx.R.bar_states("XUSD", "1d", None, tmp_path)
    got = bx.daily_regimes("XUSD", days, data=tmp_path)
    known = [(d, g) for d, g in zip(days, got) if g is not None]
    assert known and all(g == f"{st.loc[d, 'regime_trend']} {st.loc[d, 'regime_agitation']}" for d, g in known)
    assert got[0] is None                                             # no history yet: unknown
    assert bx.daily_regimes("XUSD", [days[-1] + pd.Timedelta(days=5)], data=tmp_path) == [None]   # no such day
