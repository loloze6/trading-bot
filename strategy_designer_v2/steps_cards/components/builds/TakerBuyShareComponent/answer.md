# TakerBuyShareComponent: night20261217_data_map | buying against selling volume made usable (no plan: built with series 2) | TakerBuyShareComponent

## attempt 1 (written by hand with the data map's series 2, not by the step's model)

answer: built
class: TakerBuyShareComponent
settings: {"period": 7}
reason: No component reads the aggressor side: our Kraken bars carry none (their taker_buy_* columns are empty). The feeds `taker_buy_volume` and `taker_total_volume` (the coin's Binance spot pair, one row a day) give it; this class is their volume-weighted share over a window, minus one half: the fewest component that opens "trades and the order book" with flow and liquidity.

table: Feed-based components (non-OHLCV data)
row: | `TakerBuyShareComponent` | `period` (1) | sum of `taker_buy_volume` over the last `period` rows / sum of `taker_total_volume` over the same rows − 0.5, bar t included: the share of the coin's traded volume bought by takers (orders that crossed the spread to buy), volume-weighted, minus one half | −0.5 to +0.5, signed; above 0 when buyers were the more aggressive side, below 0 when sellers were; usually within a few hundredths of 0 | graded | share of volume (dimensionless) | `period` (1) | `taker_buy_volume` and `taker_total_volume` (feeds: the strategy needs them, the engine adds them): the coin's Binance spot pair against USDT, one row a day (Feeds, below). **Daily bars only**: on a shorter bar the engine refuses the feed. A NaN among the rows read (a day without trades on Binance, or the coin not listed there yet: BTC, ETH from 2017-08, most coins 2019-2020), a missing column, or a zero total gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | the aggressor side of the flow (buying against selling volume), which our Kraken bars do not carry. Opens "trades and the order book", flow and liquidity. No `scaling_factor`: scale it with transforms; `negate` gives the sellers' share reading |

```python class
class TakerBuyShareComponent(SubStrategyComponent):
    """
    The share of the coin's traded volume bought by takers over the last `period` bars, minus one half:

        raw_value = sum(taker_buy_volume) / sum(taker_total_volume) - 0.5   (the last `period` rows, bar t included)

    Takers are the orders that crossed the spread; a buying taker pays the ask. Above 0 when buyers were the more
    aggressive side, below 0 when sellers were; volume-weighted over the window (a busy day counts more). The volumes
    are those of the coin's Binance spot pair against USDT (data/fetchers/taker_volume_fetcher.py: the largest spot
    market of these coins; our Kraken bars carry no aggressor side), one row a day: daily bars only (the feed's window
    is one day; the engine refuses it on shorter bars). Units: share of volume (dimensionless), -0.5 to +0.5; usually
    within a few hundredths of 0. Warm-up: `period` rows. NaN: a NaN among the rows read (no trades that day on
    Binance, or the coin not listed there yet), a missing column, or a zero total.

    WHY THIS CANNOT LEAK: it reads only the two feed columns of the last `period` rows, bar t included; a day's row
    holds that day's trades and is attached only to a bar closing at or after the day's end (feed window one day,
    DataManager's causality guard).
    """

    consumes_feeds = ("taker_buy_volume", "taker_total_volume")

    def __init__(self, name="Taker buy share", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("TakerBuyShareComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'taker_volume_missing'}
            return
        buy = pd.to_numeric(data['taker_buy_volume'].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        total = pd.to_numeric(data['taker_total_volume'].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(buy).any() or np.isnan(total).any() or total.sum() <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'taker_volume_missing'}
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
    b = [float(x) for x in list(df["taker_buy_volume"])]
    v = [float(x) for x in list(df["taker_total_volume"])]
    sb, sv = 0.0, 0.0
    for k in range(n):
        x, y = b[len(b) - 1 - k], v[len(v) - 1 - k]
        if x != x or y != y:
            return float("nan")
        sb, sv = sb + x, sv + y
    if sv <= 0:
        return float("nan")
    return sb / sv - 0.5
```

classing: {"information": "trades and the order book", "reading": "level", "source_of_return": "flow and liquidity", "direction": 0, "signal_form": "", "method": "one rule", "why": "the share of the coin's traded volume bought by takers over a window, minus one half: buying against selling volume (the aggressor side), on the coin's Binance spot pair"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 190 classes: passed
real data (component_harness.check_real_data, daily, 41 coins, never a final coin, the feeds read as the engine attaches them, `feed_on_bars`): 90,952 bars; 0 without a value on 38 coins; on XMR (1,010 bars), OCEAN (877) and STORJ (83) the bars without a value are exactly the days after Binance's last day for the pair (delisted: 2024-02-20, 2024-07-01, 2026-09-03), where the data is missing (rule 4); a backtest window there is not run (coverage ends at the last day)
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_taker.py
