# CloseFromMidRangeInMeanRangesComponent: live_20261214_h016_run | 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d | CloseOffMidRangePercentComponent

## attempt 1

answer: built
class: CloseFromMidRangeInMeanRangesComponent
settings: {"base": "percent"}
reason: No component gives the close's distance from the bar's mid-range as a percent of the close. `CloseFromMidRangeInMeanRangesComponent` measures the same quantity, close[t] − (high[t] + low[t]) / 2, against the mean bar range, and `CloseOffMidRangeInUsualMovesComponent` doubles it and divides by the return std, which no config step undoes. The same quantity against another base is the same measure, so `CloseFromMidRangeInMeanRangesComponent` gains a `base` setting whose default "mean_range" keeps today's output.

table: Directional components
row: | `CloseFromMidRangeInMeanRangesComponent` | `base_period` (20), `base` ("mean_range") | `base` "mean_range": (close[t] − (high[t] + low[t]) / 2) / B, B = mean(high[i] − low[i]) over i = t-`base_period`+1 .. t, bar t included; 0.0 when B = 0. Equal to (2 x loc − 1) / 2 x (high[t] − low[t]) / B, loc = (close[t] − low[t]) / (high[t] − low[t]). `base` "percent": (close[t] − (high[t] + low[t]) / 2) / close[t] x 100 (`base_period` not read). With "percent": (close[t] − (high[t] + low[t]) / 2) / close[t] x 100 | "mean_range": signed, −`base_period`/2 to +`base_period`/2 on real bars (−10 to +10 at the default; the mean includes bar t's range). "percent": signed, below +50 on real bars (close − mid <= (close − low) / 2 < close / 2), unbounded below in principle, a few percent in practice. Both are positive when the close is above the middle of the day's range, negative below it, and 0 at the middle or for a zero-range bar. "mean_range" grows linearly with the close's distance from the middle and as the day's range widens against its mean. "percent" grows linearly with that distance in percent of the close | graded | "mean_range": mean bar ranges. "percent": percent of the close | `base_period` with "mean_range" (20); 1 with "percent" | "mean_range": high, low (last `base_period` rows), close (bar t). "percent": high, low, close of bar t only. A NaN in any value read gives NaN. "mean_range": B = 0 (`base_period` zero-range bars in a row, never on real bars) gives 0.0, because the distance is then 0 too. "percent": a close[t] not above 0 gives NaN (never on real bars). These settings raise when the component is built: `base_period` not an integer >= 1, `base` other than "mean_range" or "percent" | stateless; continuous in the prices. `base` "mean_range" (default) is the original output, unchanged. "percent" counts the same distance in percent of the close. No config step undoes the division by the mean range, and `CloseOffMidRangeInUsualMovesComponent` doubles the distance and divides by the return std, hence the setting. At the default on 1d bars it is the close's height above the day's mid-range in 20-day mean daily ranges; with "percent" it is that height in percent of the close. Not `BreakoutInMeanRangesComponent`, which measures from a window extreme and is one-sided. It ignores the open and the volume. `negate` gives the fade reading. No `scaling_factor`: scale it with transforms |

```python class
class CloseFromMidRangeInMeanRangesComponent(SubStrategyComponent):
    """
    The close's distance from the middle of bar t's own range, on every bar:

        mid = (high[t] + low[t]) / 2
        base = "mean_range" (default):
            B = mean(high[i] - low[i]) over i = t - base_period + 1 .. t   (bar t included)
            raw_value = (close[t] - mid) / B          (0.0 when B = 0)
        base = "percent":
            raw_value = (close[t] - mid) / close[t] x 100   (base_period not read)

    Range & sign: signed; positive when the close is above the middle of the day's range, negative below it,
    and 0 at the middle or for a zero-range bar. "mean_range" runs from -base_period/2 to +base_period/2 on real
    bars, because the mean includes bar t's range. "percent" is below +50 on real bars and is unbounded below in
    principle (a few percent in practice). Both grow linearly with the close's distance from the middle.
    The default (base "mean_range") is the original output, unchanged.
    Warm-up: base_period rows with "mean_range"; 1 row with "percent".

    NaN: a NaN high, low or close among the values read gives NaN. "mean_range": B = 0 (base_period zero-range
    bars in a row, never on real bars) gives 0.0, because the distance is then 0 too. "percent": a close[t] not
    above 0 gives NaN (never on real bars).
    Building the component raises for a base_period that is not an integer >= 1, or a base other than
    "mean_range" or "percent".

    WHY THIS CANNOT LEAK: it reads the high, low and close of bar t (the last row of data) and, with
    "mean_range", the highs and lows of the last base_period rows ending at bar t; no later row is read.
    """

    def __init__(self, name="CloseFromMidRangeInMeanRanges", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        bp = self.parameters.get("base_period", 20)
        if isinstance(bp, bool):
            raise ValueError(f"CloseFromMidRangeInMeanRangesComponent: base_period must be an integer >= 1, got {bp!r}")
        try:
            bp_int = int(bp)
        except (TypeError, ValueError):
            raise ValueError(f"CloseFromMidRangeInMeanRangesComponent: base_period must be an integer >= 1, got {bp!r}")
        if bp_int != bp or bp_int < 1:
            raise ValueError(f"CloseFromMidRangeInMeanRangesComponent: base_period must be an integer >= 1, got {bp!r}")
        self.base_period = bp_int
        self.base = self.parameters.get("base", "mean_range")
        if self.base not in ("mean_range", "percent"):
            raise ValueError(
                f"CloseFromMidRangeInMeanRangesComponent: base must be 'mean_range' or 'percent', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        h = float(data['high'].iloc[-1])
        lo = float(data['low'].iloc[-1])
        c = float(data['close'].iloc[-1])
        if np.isnan(h) or np.isnan(lo) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        dist = c - (h + lo) / 2.0
        if self.base == "percent":
            if not c > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(dist / c * 100.0)
            self.debug_info = {'distance': dist, 'base': self.base}
        else:
            highs = data['high'].astype(float).iloc[-self.base_period:]
            lows = data['low'].astype(float).iloc[-self.base_period:]
            if highs.isna().any() or lows.isna().any():
                self._raw_value = float("nan")
            else:
                b = float((highs - lows).mean())
                self._raw_value = 0.0 if b == 0 else float(dist / b)
                self.debug_info = {'distance': dist, 'mean_range': b, 'base': self.base}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return 1 if self.base == "percent" else self.base_period
```

```python hand
def hand(df, params):
    bp = int(params.get("base_period", 20))
    base = params.get("base", "mean_range")
    hi = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    cl = [float(x) for x in list(df["close"])]
    t = len(cl) - 1
    h, l, c = hi[t], lo[t], cl[t]
    if h != h or l != l or c != c:
        return float("nan")
    middle = (h + l) / 2.0
    if base == "percent":
        if not c > 0:
            return float("nan")
        return (c - middle) / c * 100.0
    total = 0.0
    for k in range(bp):
        a = hi[t - k]
        b = lo[t - k]
        if a != a or b != b:
            return float("nan")
        total = total + (a - b)
    mean_range = total / bp
    if mean_range == 0:
        return 0.0
    return (c - middle) / mean_range
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "how far bar t's close sits above (or below) the middle of its own high-low range, in mean bar ranges or, with base=percent, in percent of the close"}

checks:
CloseFromMidRangeInMeanRangesComponent: every check passed
the bot's suite: = 1841 passed, 16 skipped, 75 deselected, 97237 warnings in 431.96s (0:07:11) ==
