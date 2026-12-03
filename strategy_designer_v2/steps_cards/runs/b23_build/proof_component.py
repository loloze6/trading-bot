"""B23 proof 2: the bot's VolatilityMedianAgeComponent (vol_period 90, lookback_period 365, max_bars 20) and
MovingAverageAgeComponent (period 200, max_bars 20) against the shared calculation (common/regime.py), bar by bar, on
BTC, ETH, ADA daily: the component is handed the rows up to each bar, as the engine does. Why this cannot leak: both
read closes up to each day."""
import sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(STEPS / "common"), str(STEPS / "topics/57_review/regime"), str(STEPS.parents[1] / "trading-bot")]
import regime as R  # noqa: E402
from round3 import closes  # noqa: E402
from strategies.strategy_components import VolatilityMedianAgeComponent, MovingAverageAgeComponent  # noqa: E402

for coin in ("BTC", "ETH", "ADA"):
    c = closes(coin)
    for label, comp, want in (("agitation", VolatilityMedianAgeComponent("x", parameters={"vol_period": 90, "lookback_period": 365, "max_bars": 20}), R.agitation_age(c)),
                              ("trend", MovingAverageAgeComponent("x", parameters={"period": 200, "max_bars": 20}), R.trend_age(c))):
        need = comp.get_required_periods(); n = diff = 0
        for t in range(need, len(c) + 1):
            comp.update(pd.DataFrame({"close": c.iloc[max(0, t - need):t].values}))
            n += 1; diff += comp._raw_value != want.iloc[t - 1]
        print(f"{coin} {label}: {n} bars compared (from bar {need}), {diff} differ; shared calculation known from bar {int(want.notna().values.argmax()) + 1}")
