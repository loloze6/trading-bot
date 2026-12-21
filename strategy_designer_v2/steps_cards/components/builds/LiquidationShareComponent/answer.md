# LiquidationShareComponent: night20261217_data_map | the venue perpetual's day made usable (no plan: built with series 3) | LiquidationShareComponent

## attempt 1 (written by hand with the data map's series 3, not by the step's model)

answer: built
class: LiquidationShareComponent
settings: {"period": 3}
reason: No component reads forced flow. The venue perpetual's daily liquidations and volumes (Kraken Futures analytics) give it; this class is the liquidated share of the volume over a window.

table: Feed-based components (non-OHLCV data)
row: | `LiquidationShareComponent` | `period` (1) | sum of `liquidation_volume` over the last `period` rows / sum of (`perp_buy_volume` + `perp_sell_volume`) over the same rows, bar t included: the share of the venue perpetual's traded volume that was liquidated (positions closed by force) | 0 and up, never negative; no direction; usually below 0.05, higher in a cascade | graded | share of volume (dimensionless) | `period` (1) | `liquidation_volume`, `perp_buy_volume`, `perp_sell_volume` (feeds: the coin's Kraken Futures perpetual, one row a day, Feeds below). **Daily bars only**. A NaN among the rows read (before the perpetual's first day on the API: 2022-03 for most coins, 2023 for INJ, LDO, SHIB), a missing column, or no volume gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | forced flow on the live bot's own market; says how forced the trading was, not which way (combine with a price move for a direction). No `scaling_factor`: scale it with transforms |

```python class
class LiquidationShareComponent(SubStrategyComponent):
    """
    The share of the venue perpetual's traded volume that was liquidated over the last `period` bars:

        raw_value = sum(liquidation_volume) / sum(perp_buy_volume + perp_sell_volume)   (the last `period` rows)

    A liquidation is a position closed by force when its margin runs out: selling it does not reflect a view, so a
    high share marks forced flow (a cascade), after which prices often come back. Volumes of the coin's Kraken Futures
    perpetual (PF_<COIN>USD, the live bot's market), one row a day (data/fetchers/kraken_futures_analytics_fetcher.py):
    daily bars only. Units: share of volume (dimensionless), 0 and up; usually below 0.05. No direction (it says how
    forced the trading was, not which way; the price says which way). Warm-up: `period` rows. NaN: a NaN among the rows
    read (before the perpetual's first day, from 2022-03 to 2023-05 by coin), a missing column, or no volume.

    WHY THIS CANNOT LEAK: it reads only the three feed columns of the last `period` rows, bar t included; a day's row
    holds that closed day and is attached only to a bar closing at or after the day's end (feed window one day).
    """

    consumes_feeds = ("liquidation_volume", "perp_buy_volume", "perp_sell_volume")

    def __init__(self, name="Liquidation share", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("LiquidationShareComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        rows = data[list(self.consumes_feeds)].iloc[-self.period:].apply(pd.to_numeric, errors="coerce")
        liq = rows["liquidation_volume"].to_numpy(dtype=float)
        vol = (rows["perp_buy_volume"] + rows["perp_sell_volume"]).to_numpy(dtype=float)
        if np.isnan(liq).any() or np.isnan(vol).any() or vol.sum() <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        self._raw_value = float(liq.sum() / vol.sum())
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period
```

```python hand
def hand(df, params):
    n = int(params.get("period", 1))
    liq = [float(x) for x in list(df["liquidation_volume"])]
    buy = [float(x) for x in list(df["perp_buy_volume"])]
    sell = [float(x) for x in list(df["perp_sell_volume"])]
    sl, sv = 0.0, 0.0
    for k in range(n):
        i = len(liq) - 1 - k
        if liq[i] != liq[i] or buy[i] != buy[i] or sell[i] != sell[i]:
            return float("nan")
        sl, sv = sl + liq[i], sv + buy[i] + sell[i]
    if sv <= 0:
        return float("nan")
    return sl / sv
```

classing: {"information": "derivatives", "reading": "level", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the share of the venue perpetual's traded volume liquidated (closed by force) over a window: how forced the trading was, not which way"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 192 classes: passed
real data (component_harness.check_real_data, daily, 41 coins, never a final coin, the feeds as the engine attaches them): 62,754 bars; without a value once warm, at period 1: the days with no volume on the perpetual (0/0: OCEAN 903 and STORJ 103, delisted perpetuals, and 1 to 38 days on 17 thin coins), at period 14 only OCEAN and STORJ; the data itself holds no volume there. On 5 coins at the default: median 0, 95th percentile 0.065
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_perp.py
