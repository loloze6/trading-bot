"""A veto's transforms count in the regime detector's history length (night of 2026-12-18).

Before: a detector component kept only its own warm-up (and the score regimes' transforms), so a veto standardised over
90 bars read a 4-value history, standardise returned 0.0 on every bar, and a veto "below 10" fired on every bar (run
n1218_lending_rate_run, 133-01: chop on 122 of 122 bars, 0 trades). Real rows: Bitfinex's dollar lending rate.
"""
from pathlib import Path

import pandas as pd

from strategies.regime_engine import ConfigDrivenRegimeEngine

HERE = Path(__file__).resolve().parent
RATE = pd.read_csv(HERE.parent / "local_data" / "bitfinex_fUSD_p30_1d.csv")["bitfinex_usd_lending"].astype(float)

CONFIG = {
    "mode": "threshold_rules",
    "components": [
        {"id": "rate", "class": "strategies.strategy_components.LendingRateLevelComponent", "params": {"period": 1}},
        {"id": "fall3", "class": "strategies.strategy_components.PriceEvolutionOnPeriodComponent",
         "params": {"comparison_period": 3}},
    ],
    "vetoes": [{"id": "rate", "transforms": [{"op": "standardise", "params": {"window": 90, "min_periods": 22}}],
                "rules": [{"op": "lt", "value": 10.0}], "result": "chop"}],
    "rules": [],
    "default_regime": "unknown",
}


def _bars(n):
    rate = RATE.iloc[1000:1000 + n].to_numpy()
    close = [100.0 + i for i in range(n)]
    return pd.DataFrame({"open": close, "high": close, "low": close, "close": close, "volume": [1.0] * n,
                         "bitfinex_usd_lending": rate},
                        index=pd.date_range("2019-04-28", periods=n, freq="D", tz="UTC"))


def test_the_history_covers_the_vetos_window():
    assert ConfigDrivenRegimeEngine(CONFIG).lookback >= 91


def test_a_standardised_veto_reads_the_rate_not_a_silent_zero():
    eng = ConfigDrivenRegimeEngine(CONFIG)
    data = _bars(200)
    fired = 0
    for t in range(1, len(data) + 1):
        eng.update(data.iloc[:t])
        if t > 100:
            regime, debug = eng.classify()
            fired += debug.get("forced_by_veto") == "chop"
    # the rate is below its 90-day mean on some days and above it on others: the veto fires on some bars, not all
    assert 0 < fired < 100
