# TradeCountRatioComponent: n1217_tradesize_run | 133-03_small-trade-burst-move-reverts_1d | TradeCountRatioComponent

## attempt 1

answer: built
class: TradeCountRatioComponent
settings: {"period": 30}
reason: No component reads the number of trades against its own norm. `VolumeRatioComponent` reads the traded quantity, and `AverageTradeSizeComponent` and `MoveSignedTradeSizeRunExcessComponent` read volume per trade. The count of trades is a different quantity, so one new class computes it from the `trade_count` feed, which is in the coin's own data.

table: Hedges and filters
row: | `TradeCountRatioComponent` | `period` (30) | trade_count[t] / mean(trade_count[t-`period`] .. trade_count[t-1]) − 1, bar t left out of its base. At the default: trade_count[t] / mean(trade_count[t-30 .. t-1]) − 1 | −1 and up, unbounded above, signed around 0; no direction. 0 when bar t has its usual number of trades, above 0 and growing as the count jumps above its prior mean, below 0 on a thinner day | graded | ratio minus 1 (0.5: half again as many trades as usual) | `period` + 1 (31) | `trade_count` only (a feed: Kraken's own count of the bar's trades, any bar size), over bar t and bars t-`period` .. t-1. A NaN count among those rows (a bar without trades has no count; APT has none) or a missing column gives NaN. A base mean not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` not an integer >= 1 | stateless. The base excludes bar t, so bar t's own burst cannot raise its own norm. Continuous in the counts. It is not `VolumeRatioComponent`, which reads volume, and not `AverageTradeSizeComponent`, which reads volume per trade. `consumes_feeds` = ("trade_count",). No `scaling_factor`: scale it with transforms |

```python class
class TradeCountRatioComponent(SubStrategyComponent):
    """
    Number of trades on bar t against its own prior norm, on every bar:

        raw_value = trade_count[t] / mean(trade_count[t-period .. t-1]) - 1     (bar t excluded from the base)

    At the default (period 30): trade_count[t] / mean(trade_count[t-30 .. t-1]) - 1.
    Range and sign: -1 and up, unbounded above (the base excludes bar t), signed around 0, no direction.
    It is 0 when bar t trades its usual number of times. It grows continuously as the count rises above
    its prior mean, and it is negative on a thinner bar.
    Warm-up: period + 1 rows, bar t included.

    NaN: a NaN trade_count on bar t or in the base (a bar without trades, a coin without counts), or a
    missing `trade_count` column, gives NaN. A base mean not above 0 gives NaN (never on real bars).
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `trade_count` column of the last period + 1 rows of data
    (bars t-period .. t). A bar's trade count is known at that bar's close.
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="TradeCountRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"TradeCountRatioComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"TradeCountRatioComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"TradeCountRatioComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "trade_count" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"error": "missing trade_count column"}
            return
        tc = pd.to_numeric(data["trade_count"], errors="coerce").astype(float)
        current = float(tc.iloc[-1])
        base = tc.iloc[-(self.period + 1):-1]
        if np.isnan(current) or base.isna().any():
            self._raw_value = float("nan")
        else:
            den = float(base.mean())
            if not den > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(current / den - 1.0)
        self.confidence = 1.0
        self.debug_info = {"trade_count": current, "base_mean": float(base.mean(skipna=False))}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 30))
    if "trade_count" not in df.columns:
        return float("nan")
    c = []
    for x in list(df["trade_count"]):
        try:
            c.append(float(x))
        except (TypeError, ValueError):
            c.append(float("nan"))
    t = len(c) - 1
    today = c[t]
    if today != today:
        return float("nan")
    total = 0.0
    for k in range(1, n + 1):
        x = c[t - k]
        if x != x:
            return float("nan")
        total = total + x
    mean = total / n
    if not mean > 0:
        return float("nan")
    return today / mean - 1.0
```

classing: {"information": "trades and the order book", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the bar's number of trades against its mean over the prior 30 bars, minus 1"}

checks:
TradeCountRatioComponent: every check passed
the bot's suite: = 1889 passed, 16 skipped, 76 deselected, 97582 warnings in 639.23s (0:10:39) ==
