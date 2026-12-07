"""run_protocol.py --cost-model-override (backtest-cost-override, 2026-12-07): a per-run cost model handed to the
launcher's existing cost_model_override.

- load_cost_model_override: the accepted shapes; every other shape refused before any backtest (EXIT_NO_DATA_TOUCHED);
- the wiring: with the option, every run_backtest() call receives the override and the fee as its commission; without
  it, run_backtest() is called exactly as before (no cost_model_override argument at all).
The proof that the engine charges it (fills and fees per coin) and that runs without it are unchanged is the build's
rerun on fixed inputs (strategy_designer_v2/steps_cards/runs/BACKTEST_COST_OVERRIDE_BUILD_RUN.md).
"""
import json
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "backtest"))

import run_protocol as rp  # noqa: E402


def _write(tmp_path, obj, name="o.json"):
    p = tmp_path / name
    p.write_text(obj if isinstance(obj, str) else json.dumps(obj))
    return p


@pytest.mark.parametrize("obj", [
    {"fee_bps": 5, "slippage_bps": {"BTCUSD": 0.5, "default": 9.0}},
    {"fee_bps": 0},
    {"slippage_bps": 3.5},
    {"slippage_bps": {"default": 0}},
])
def test_accepted_shapes(tmp_path, obj):
    assert rp.load_cost_model_override(_write(tmp_path, obj)) == obj


@pytest.mark.parametrize("obj", [
    "not json", {}, {"fee": 5}, {"fee_bps": -1}, {"fee_bps": "5"}, {"fee_bps": True},
    {"slippage_bps": {"BTCUSD": 1.0}},                       # no default: an unlisted symbol would have no cost
    {"slippage_bps": {"BTCUSD": -1.0, "default": 1.0}}, {"slippage_bps": [1.0]}, [1, 2],
])
def test_refused_shapes(tmp_path, obj):
    with pytest.raises(SystemExit) as e:
        rp.load_cost_model_override(_write(tmp_path, obj))
    assert e.value.code == rp.EXIT_NO_DATA_TOUCHED


def test_missing_file_is_refused(tmp_path):
    with pytest.raises(SystemExit) as e:
        rp.load_cost_model_override(tmp_path / "none.json")
    assert e.value.code == rp.EXIT_NO_DATA_TOUCHED


class _Stop(Exception):
    pass


def _first_call(monkeypatch, tmp_path, extra):
    """Run run_protocol.main on a one-window daily protocol until its first run_backtest() call; return its kwargs."""
    seen = {}

    def stub(*a, **kw):
        seen.update(kw)
        raise _Stop

    monkeypatch.setattr(rp, "run_backtest", stub)
    import venue_resolver as vr
    proto = {"symbols": ["BTCUSD"], "timeframe": "1d",
             "windows": [{"label": "t", "test": {"start": "2020-03-01", "end": "2020-03-31"}}], **vr.resolve("kraken", "perp")}
    pp = _write(tmp_path, proto, "protocol.json")
    config = PROJECT_ROOT / "tests" / "fixtures" / "warmup_prefetch_check_config.json"
    monkeypatch.setattr(sys, "argv", ["run_protocol.py", str(config), str(pp), "--out-dir", str(tmp_path / "out"),
                                      "--legacy-verdict-retired", "--trades-file-in-out-dir", *extra])
    with pytest.raises(_Stop):
        rp.main()
    return seen


def test_without_the_option_run_backtest_is_called_as_before(monkeypatch, tmp_path):
    kw = _first_call(monkeypatch, tmp_path, [])
    assert "cost_model_override" not in kw
    assert kw["commission_rate"] == pytest.approx(5 / 10000)               # cost_model.json's kraken futures fee


def test_the_option_reaches_run_backtest_with_its_fee(monkeypatch, tmp_path):
    o = {"fee_bps": 7.0, "slippage_bps": {"BTCUSD": 2.0, "default": 50.0}}
    kw = _first_call(monkeypatch, tmp_path, ["--cost-model-override", str(_write(tmp_path, o))])
    assert kw["cost_model_override"] == o
    assert kw["commission_rate"] == pytest.approx(7 / 10000)


def test_commission_bps_still_wins_for_the_fee(monkeypatch, tmp_path):
    o = {"fee_bps": 7.0, "slippage_bps": 2.0}
    kw = _first_call(monkeypatch, tmp_path, ["--cost-model-override", str(_write(tmp_path, o)), "--commission-bps", "3"])
    assert kw["cost_model_override"] == o and kw["commission_rate"] == pytest.approx(3 / 10000)
