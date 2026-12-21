# PerpBuyShareComponent: night20261217_data_map | the venue's own buying against selling made readable (no plan: the flow theme pointed at the venue) | PerpBuyShareComponent

## attempt 1 (written by hand with the data map, not by the step's model)

answer: built
class: PerpBuyShareComponent
settings: {"period": 7}
reason: The flow theme now names the venue perpetual's flow (the Binance spot flow is fetched, not yet usable), and no component read the venue's takers' buying against selling. Its feeds exist (series 3); this class is the buyers' share of that volume over a window.

table: Feed-based components (non-OHLCV data)
row: | `PerpBuyShareComponent` | `period` (1) | sum of `perp_buy_volume` over the last `period` rows / sum of (`perp_buy_volume` + `perp_sell_volume`) over the same rows − 0.5, bar t included: the share of the venue perpetual's traded volume bought by takers (orders that crossed the spread to buy), volume-weighted, minus one half | −0.5 to +0.5, signed; above 0 when buyers were the more aggressive side, below 0 when sellers were; wide on a single day (5th to 95th percentile −0.35 to +0.32 at period 1 on 5 coins, median −0.02), narrower over a window | graded | share of volume (dimensionless) | `period` (1) | `perp_buy_volume`, `perp_sell_volume` (feeds: the coin's Kraken Futures perpetual, one row a day, Feeds below). **Daily bars only**. A NaN among the rows read (before the perpetual's first day on the API: 2022-03 for most coins, 2023 for INJ, LDO, SHIB), a missing column, or no volume gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | the aggressor side of the flow (buying against selling volume) on the live bot's own market: the venue's flow. Opens "trades and the order book", flow and liquidity. No `scaling_factor`: scale it with transforms; `negate` gives the sellers' share reading |

```python class
class PerpBuyShareComponent(SubStrategyComponent):
    """
    The share of the venue perpetual's traded volume bought by takers over the last `period` bars, minus one half:

        raw_value = sum(perp_buy_volume) / sum(perp_buy_volume + perp_sell_volume) - 0.5   (the last `period` rows)

    Takers are the orders that crossed the spread; a buying taker pays the ask. Above 0 when buyers were the more
    aggressive side on the coin's Kraken Futures perpetual (PF_<COIN>USD, the live bot's own market), below 0 when
    sellers were; volume-weighted over the window (a busy day counts more). One row a day
    (data/fetchers/kraken_futures_analytics_fetcher.py): daily bars only. Units: share of volume (dimensionless), -0.5
    to +0.5; wide on a single day (on 5 coins, the 5th to 95th percentile -0.35 to +0.32 at period 1, median -0.02),
    narrower over a window. Warm-up: `period` rows. NaN: a NaN among the rows read (before the
    perpetual's first day, from 2022-03 to 2023-05 by coin), a missing column, or no volume. The same measure as
    TakerBuyShareComponent, read on the venue's own perpetual instead of Binance's spot market.

    WHY THIS CANNOT LEAK: it reads only the two feed columns of the last `period` rows, bar t included; a day's row
    holds that closed day and is attached only to a bar closing at or after the day's end (feed window one day).
    """

    consumes_feeds = ("perp_buy_volume", "perp_sell_volume")

    def __init__(self, name="Perpetual buy share", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("PerpBuyShareComponent", self.parameters.get("period", 1))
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
        buy = rows["perp_buy_volume"].to_numpy(dtype=float)
        total = (rows["perp_buy_volume"] + rows["perp_sell_volume"]).to_numpy(dtype=float)
        if np.isnan(buy).any() or np.isnan(total).any() or total.sum() <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        self._raw_value = float(buy.sum() / total.sum() - 0.5)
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
    buy = [float(x) for x in list(df["perp_buy_volume"])]
    sell = [float(x) for x in list(df["perp_sell_volume"])]
    sb, st = 0.0, 0.0
    for k in range(n):
        i = len(buy) - 1 - k
        if buy[i] != buy[i] or sell[i] != sell[i]:
            return float("nan")
        sb, st = sb + buy[i], st + buy[i] + sell[i]
    if st <= 0:
        return float("nan")
    return sb / st - 0.5
```

classing: {"information": "trades and the order book", "reading": "level", "source_of_return": "flow and liquidity", "direction": 0, "signal_form": "", "method": "one rule", "why": "the share of the venue perpetual's traded volume bought by takers over a window, minus one half: buying against selling volume (the aggressor side) on the live bot's own market"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 196 classes: passed
real data (component_harness.check_real_data, daily, 41 coins, never a final coin, the feeds as the engine attaches them): 62,754 bars; without a value once warm, at period 1: the days with no volume on the perpetual (0/0: OCEAN 903 and STORJ 103, delisted perpetuals, and 1 to 38 days on 17 thin coins), at period 14 only OCEAN and STORJ, as LiquidationShareComponent (the same volumes); on 5 coins at the default: median -0.02, 5th percentile -0.35, 95th +0.32
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_perpflow.py
