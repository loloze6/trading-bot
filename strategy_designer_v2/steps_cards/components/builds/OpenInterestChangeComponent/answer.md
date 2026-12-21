# OpenInterestChangeComponent: night20261217_data_map | the venue perpetual's day made usable (no plan: built with series 3) | OpenInterestChangeComponent

## attempt 1 (written by hand with the data map's series 3, not by the step's model)

answer: built
class: OpenInterestChangeComponent
settings: {"period": 7}
reason: No component reads open interest. The venue perpetual's daily open interest (Kraken Futures analytics, from 2023-03-07) gives it; this class is its log change over a window.

table: Feed-based components (non-OHLCV data)
row: | `OpenInterestChangeComponent` | `period` (7) | log(`open_interest`[t] / `open_interest`[t − `period`]): the change of the venue perpetual's open interest (contracts open at the day's end) over `period` bars | unbounded, signed; above 0 when positions were added, below 0 when closed; no direction of the price by itself | graded | log change (0.10 is about +10.5 %) | `period` + 1 (8) | `open_interest` (a feed: the coin's Kraken Futures perpetual, from 2023-03-07, one row a day, carried forward). **Daily bars only**. Either value missing or not above 0, or a missing column, gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | leverage building up or unwinding on the live bot's own market. No `scaling_factor`: scale it with transforms |

```python class
class OpenInterestChangeComponent(SubStrategyComponent):
    """
    How much the venue perpetual's open interest changed over the last `period` bars, in log terms:

        raw_value = log(open_interest[t] / open_interest[t - period])

    Open interest is the number of contracts open (in coins) at a day's end: it rises when new positions (and leverage)
    are added, and falls when positions are closed, by choice or by force. Rising open interest with a rising price is
    the crowd adding longs; a crowded side is the fuel of a squeeze. The coin's Kraken Futures perpetual
    (PF_<COIN>USD), one row a day (data/fetchers/kraken_futures_analytics_fetcher.py): daily bars only. Units: log
    change (0.10 is about +10.5 %). No direction by itself (the price says which side was added). Warm-up: `period` + 1
    rows. NaN: either value missing (before 2023-03-07, the API's first open interest, or the perpetual's first day) or
    not above 0, or a missing column.

    WHY THIS CANNOT LEAK: it reads only the open_interest column of rows t and t - period; a day's value is the open
    interest at that day's end, attached only to a bar closing at or after it (feed window one day).
    """

    consumes_feeds = ("open_interest",)

    def __init__(self, name="Open interest change", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("OpenInterestChangeComponent", self.parameters.get("period", 7))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "open_interest" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'open_interest_missing'}
            return
        now = pd.to_numeric(data["open_interest"].iloc[-1], errors="coerce")
        then = pd.to_numeric(data["open_interest"].iloc[-1 - self.period], errors="coerce")
        if not (now > 0 and then > 0):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'open_interest_missing'}
            return
        self._raw_value = float(np.log(now / then))
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 7))
    oi = [float(x) for x in list(df["open_interest"])]
    now, then = oi[len(oi) - 1], oi[len(oi) - 1 - n]
    if not (now > 0 and then > 0):
        return float("nan")
    return math.log(now / then)
```

classing: {"information": "derivatives", "reading": "move", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the log change of the venue perpetual's open interest over a window: leverage added or removed, not which way the price goes"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 192 classes: passed
real data (component_harness.check_real_data, daily, 41 coins, never a final coin): 54,396 bars; without a value once warm: CFX 2 and PAXG 3 bars, where the open interest is 0 (log undefined); 0 on the other 39 coins. On 5 coins at the default: median 0.011, 95th percentile 0.52
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_perp.py
