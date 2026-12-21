# FundingRateComponent: night20261217_data_map | the funding series made usable (no plan: built with stage D) | FundingRateComponent (a window)

## attempt 1 (written by hand with stage D of the data map, not by the step's model)

answer: built
class: FundingRateComponent
settings: {"period": 7}
reason: The funding rate becomes readable on the workflow's venue (Kraken; `trading-bot/local_data/README.md` 3.3b). `FundingRateComponent` reads the latest print only; on daily bars that is one hourly rate of the day, on hourly bars one hour. The same measure over a window (the mean of the last `period` rows) is a setting on the same class (components card, rule 1: the same quantity over another window is one component, the window a setting), its default 1 keeping the output.

table: Feed-based components (non-OHLCV data)
row: | `FundingRateComponent` | `period` (1) | -(mean of funding_rate over the last `period` rows, bar t included) x 10000. `period` 1: -funding_rate x 10000, the latest funding print in basis points, sign flipped. With `period` 24 on 1h bars: minus the average hourly rate of the last day, in basis points | unbounded, signed; contrarian: negative when funding is positive (longs pay); on the Kraken venue a rate of 0.01 % per 8 hours (0.00125 % per hour) gives -0.125 | graded | basis points of the feed's rate: on the Kraken venue (the workflow's) a rate per hour (Binance: an 8h print) | max(2, `period`) | `funding_rate`, carried forward between prints (on a bar, the last rate stamped before its close; on 1d bars the day's last hourly rate). A missing column, None or NaN among the last `period` rows gives NaN. On the Kraken venue the history is Kraken's own from 2025-12-10 and, before it, Binance's converted to a rate per hour (from 2020-01 for BTC, most coins 2020; `trading-bot/local_data/README.md` 3.3b); a window before a coin's first rate is not run. These settings raise when the component is built: `period` not an integer >= 1 | the graded version of `FundingRateMeanReversionComponent`: no threshold, no `scaling_factor`, stateless; scale it with transforms. `period` 1 (default) is the original output, unchanged; a larger `period` averages the rate over the window (setting added 2026-12-17, the data map). `negate` gives the carry reading (positive when longs pay, so a short earns it) |

```python class
class FundingRateComponent(SubStrategyComponent):
    """
    Graded version of FundingRateMeanReversionComponent (D-051). Every bar:

        raw_value = -(mean of funding_rate over the last `period` rows, bar t included) x 10000

    the funding rate in basis points, sign flipped (contrarian: negative when longs pay). `period` 1 (the default) is
    the latest funding print, the original output, unchanged. A larger `period` is the average rate over the last
    `period` bars (setting added 2026-12-17, the data map: the same measure over a window, components card rule 1):
    on 1h bars `period` 24 is the average hourly rate a position paid over the last day; on 1d bars each row carries the
    day's last rate, so `period` 7 is the mean of the last 7 days' closing rates. No threshold and no scaling_factor:
    natural units, the config's transforms scale it (`negate` gives the carry reading: positive when longs pay).
    Units: basis points of the feed's rate. On the Kraken venue (the workflow's) the feed is
    local_data/krakenfutures_<SYMBOL>_funding_1h.csv, a rate per hour (a usual 0.01 % per 8 h reads 0.125 bp); before
    Kraken's own history the rows are Binance's, converted to the same unit (local_data/README.md 3.3b).

    Data: 'funding_rate', merged by DataManager with fill 'carry_forward'
    (CUL-355), so every bar carries the latest print known at or before it.
    No lookahead: a print is never attached before its own timestamp. A
    missing column, None or NaN among the rows read gives NaN (a data gap -- never a fabricated
    0.0, which would read as a real "no funding" print).

    WHY THIS CANNOT LEAK: it reads only the funding_rate column of the last `period` rows, bar t included; a rate is
    attached to a bar only when it was stamped before the bar's close (feed funding_rate: window 0, delay 0; the
    causality guard of DataManager refuses a later one).
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("FundingRateComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        if "funding_rate" not in data.columns:
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'funding_rate_missing'}
            return
        values = pd.to_numeric(data["funding_rate"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(values).any():
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'funding_rate_missing'}
            return

        funding_rate = float(values.mean()) if self.period > 1 else float(values[-1])
        self._raw_value = -funding_rate * 10000.0
        self.confidence = 1.0
        self.debug_info = {"funding_rate": funding_rate, **({"period": self.period} if self.period > 1 else {})}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        # 2, not 1: the strategy engine needs 2 history values before it
        # forecasts, and a component's history buffer is sized from this.
        return max(2, self.period)
```

```python hand
def hand(df, params):
    n = int(params.get("period", 1))
    r = [float(x) for x in list(df["funding_rate"])]
    total = 0.0
    for k in range(n):
        x = r[len(r) - 1 - k]
        if x != x:
            return float("nan")
        total = total + x
    return -(total / n) * 10000.0
```

classing: {"information": "derivatives", "reading": "carry", "source_of_return": "carry", "direction": 0, "signal_form": "", "method": "one rule", "why": "the funding rate (the latest, or its mean over the last `period` bars, 2026-12-17), sign flipped: against the side that pays"} (the class's existing row, its words updated for the setting)

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class: passed
real data (component_harness.check_real_data, daily, every coin with a funding file except the final coins and DASH, FET, never read; the funding read as the engine attaches it, `component_harness.funding_on_bars`, from each coin's first rate): 41 coins, 82,241 bars, 0 without a finite value once warm, 3 settings ({}, period 7, period 24)
old defaults (check_defaults, the class before the setting against the class after, 3 coins): output unchanged
the new setting changes the output on real data (check_new_setting): yes
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks.py
the bot's suite and the same-files proof: runs/NIGHT_20261217_DATA_MAP_RUN.md, stage D
