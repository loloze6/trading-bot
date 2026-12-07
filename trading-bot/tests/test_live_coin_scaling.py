"""Coin scaling (live/portfolio.py; live_preparation/03_coin_scaling.md).

The block's refusals at load, off (absent or "on": false) = the size alone, on = size x the coin's scalar x the
correlation factor, applied the same way in every mode (backtest and mock: Start.set_scales; paper and live:
PaperRun._set_scales), and one small run: off gives the same files as absent, on the same records with every scale
multiplied.
"""
import filecmp
import json
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOT))

from live import portfolio as pf  # noqa: E402

V8 = BOT / "portfolios" / "v8_12coins"
SCALED = BOT / "portfolios" / "v8_20coins_coinscaled"
BLOCK = {"on": True, "measured_on": "active days", "daily_target": 0.01047, "correlation_factor": 1.613,
         "coin_scalar": {"BTCUSD": 1.372, "ETHUSD": 1.391}, "default_scalar": 1.32}
needs_v8 = pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")


def _folder(tmp_path, coins, extra=None, keep=("018-05",)):
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True, exist_ok=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    strategies = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(keep)]
    for s in strategies:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=coins, strategies=strategies, **(extra or {}))))
    return folder / "portfolio.json"


# ---- the block at load ----------------------------------------------------------------------------------------------
@needs_v8
def test_absent_block_is_todays_logic(tmp_path):
    p = pf.load(_folder(tmp_path, ["BTCUSD"], {"size": 0.5}))
    assert p.coin_scaling is None and p.multiplier("BTCUSD") == 0.5
    assert p.sizing_record() == {} and p.sizing_line() == "size 0.5"


@needs_v8
def test_off_is_the_size_alone(tmp_path):
    p = pf.load(_folder(tmp_path, ["BTCUSD", "ETHUSD"], {"size": 0.5, "coin_scaling": dict(BLOCK, on=False)}))
    assert p.multiplier("BTCUSD") == 0.5 and p.multiplier("ETHUSD") == 0.5
    assert p.sizing_record()["coin_scaling"]["on"] is False and "coin scaling off" in p.sizing_line()


@needs_v8
def test_on_is_size_times_scalar_times_factor_and_a_missing_coin_takes_the_default(tmp_path):
    p = pf.load(_folder(tmp_path, ["BTCUSD", "ETHUSD", "SOLUSD"], {"size": 0.5, "coin_scaling": BLOCK}))
    assert p.multiplier("BTCUSD") == pytest.approx(0.5 * 1.372 * 1.613)
    assert p.multiplier("ETHUSD") == pytest.approx(0.5 * 1.391 * 1.613)
    assert p.multiplier("SOLUSD") == pytest.approx(0.5 * 1.32 * 1.613)
    # account 10,000, 3 coins, weight 0.1, record worth 1,000: the size's scale times the coin's scalar and the factor
    assert pf.scale(0.1, 10_000, 3, 1000, p.multiplier("BTCUSD")) == pytest.approx(
        pf.scale(0.1, 10_000, 3, 1000, 0.5) * 1.372 * 1.613)
    rec = p.sizing_record()["coin_scaling"]
    assert rec == dict(BLOCK, coin_scalar=BLOCK["coin_scalar"]) and "coin scaling on" in p.sizing_line()


@needs_v8
@pytest.mark.parametrize("change,cause", [
    ({"on": "yes"}, "coin_scaling.on 'yes' is not true or false"),
    ({"on": None}, "coin_scaling.on None is not true or false"),
    ({"correlation_factor": 0}, "coin_scaling.correlation_factor 0 is not a number above 0"),
    ({"correlation_factor": True}, "coin_scaling.correlation_factor True is not a number above 0"),
    ({"daily_target": -0.01}, "coin_scaling.daily_target -0.01 is not a number above 0"),
    ({"default_scalar": "x"}, "coin_scaling.default_scalar 'x' is not a number above 0"),
    ({"coin_scalar": {"BTCUSD": 0, "ETHUSD": 1.0}}, "coin_scaling.coin_scalar BTCUSD: 0 is not a number above 0"),
    ({"coin_scalar": [1.0]}, "coin_scaling.coin_scalar [1.0] is not an object"),
    ({"measured_on": 3}, "coin_scaling.measured_on 3 is not a text"),
])
def test_a_bad_block_is_refused_with_its_cause(tmp_path, change, cause):
    with pytest.raises(pf.PortfolioError) as e:
        pf.load(_folder(tmp_path, ["BTCUSD", "ETHUSD"], {"coin_scaling": dict(BLOCK, **change)}))
    assert cause in str(e.value)


@needs_v8
@pytest.mark.parametrize("on", [True, False])
def test_a_coin_with_no_scalar_and_no_default_is_refused_naming_the_coin(tmp_path, on):
    block = {k: v for k, v in BLOCK.items() if k != "default_scalar"}
    with pytest.raises(pf.PortfolioError) as e:
        pf.load(_folder(tmp_path, ["BTCUSD", "SOLUSD"], {"coin_scaling": dict(block, on=on)}))
    assert "coin SOLUSD has no scalar and there is no default_scalar" in str(e.value)
    assert "BTCUSD has no scalar" not in str(e.value)


@needs_v8
def test_a_block_that_is_not_an_object_is_refused(tmp_path):
    with pytest.raises(pf.PortfolioError, match="coin_scaling True is not an object"):
        pf.load(_folder(tmp_path, ["BTCUSD"], {"coin_scaling": True}))


@pytest.mark.skipif(not SCALED.exists(), reason="coin-scaled portfolio missing")
def test_the_coin_scaled_v8_folder_loads_on_with_its_numbers():
    p = pf.load(SCALED / "portfolio.json")
    assert p.size == 1 and p.coin_scaling.on and p.coin_scaling.correlation_factor == 1.608
    assert p.coin_scaling.measured_on == "active days"
    assert p.multiplier("DOGEUSD") == pytest.approx(0.773 * 1.608)
    assert p.multiplier("SOLUSD") == pytest.approx(1.28 * 1.608)       # not measured: the default (the median)


# ---- one function, every mode -------------------------------------------------------------------------------------
def _fake(p, tmp_path):
    insts = [SimpleNamespace(strategy=SimpleNamespace(name="s", weight=0.1), coin=c, value=1000.0)
             for c in p.coins]
    return SimpleNamespace(p=p, instances=insts, scales={}, dir=tmp_path, account=SimpleNamespace(total=lambda m: 9e3),
                           marks={}, _write=lambda *a: None), insts


@needs_v8
@pytest.mark.parametrize("mode", ["backtest_mock", "paper_live"])
def test_every_mode_sets_its_scales_with_the_multiplier(tmp_path, mode):
    from live.portfolio_paper import PaperRun
    from live.portfolio_run import Start
    p = pf.load(_folder(tmp_path, ["BTCUSD", "SOLUSD"], {"size": 2, "coin_scaling": BLOCK}))
    fake, insts = _fake(p, tmp_path)
    if mode == "backtest_mock":
        Start.set_scales(fake, "h")
    else:
        PaperRun._set_scales(fake, "h", 9e3)
    for u in insts:
        assert fake.scales[id(u)] == pytest.approx(pf.scale(0.1, 9e3, 2, 1000.0, 2) * BLOCK["correlation_factor"]
                                                   * (1.372 if u.coin == "BTCUSD" else 1.32))


# ---- a small run: absent, off, on ---------------------------------------------------------------------------------
@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_a_small_run_off_is_identical_and_on_multiplies_only_the_scales(tmp_path):
    import pandas as pd
    from live.portfolio_run import run_backtest_mode
    steps = {"BTCUSD": 0.0001, "ETHUSD": 0.001}
    runs = {}
    for variant, extra in [("absent", None), ("off", {"coin_scaling": dict(BLOCK, on=False)}),
                           ("on", {"coin_scaling": BLOCK})]:
        folder = _folder(tmp_path / variant, ["BTCUSD", "ETHUSD"], extra, keep=("074-01", "018-05"))
        runs[variant] = run_backtest_mode(folder, variant, "own", "windows", "w28", 10_000, steps,
                                          root=tmp_path / "runs")
    files = lambda d: sorted(p.relative_to(d) for p in d.rglob("*") if p.is_file())
    a, off, on = runs["absent"], runs["off"], runs["on"]
    assert files(a) == files(off) == files(on)
    differ = [f for f in files(a) if not filecmp.cmp(a / f, off / f, shallow=False)]
    assert {f.name for f in differ} <= {"portfolio.json", "session.json", "summary.md"}
    for name in ["scales.csv", "coins.csv", "account.csv"]:
        assert (a / "session_01" / name).read_bytes() == (off / "session_01" / name).read_bytes()
    records = [f for f in files(a) if "records" in f.parts]
    assert records and all(filecmp.cmp(a / f, on / f, shallow=False) for f in records)
    s0, s1 = pd.read_csv(a / "session_01/scales.csv"), pd.read_csv(on / "session_01/scales.csv")
    first = s0.hour == s0.hour.iloc[0]                    # the first scales: the same total, the same records
    expected = s0.scale * BLOCK["correlation_factor"] * s0.coin.map(BLOCK["coin_scalar"])
    assert (s1.scale[first] - expected[first]).abs().max() < 1e-12
    assert json.loads((on / "session_01/session.json").read_text())["coin_scaling"]["on"] is True
    assert "coin_scaling" not in json.loads((a / "session_01/session.json").read_text())
