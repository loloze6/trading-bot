# OpenRiseGivebackShareComponent: loop20261203b_r01_run | 102-02_intraday-fall-recovery-share_1d | OpenToLowRecoveryShare

## attempt 1

answer: built
class: OpenRiseGivebackShareComponent
settings: {"side": "fall"}
reason: No component computes (close[t] − low[t]) / (open[t] − low[t]). `OpenRiseGivebackShareComponent` computes its exact mirror under a price reflection: the share of the rise above the open that the close gives back. No config step turns one into the other, so the class gets a `side` setting. Its default, "rise", keeps today's output, and "fall" gives the share of the fall below the open that the close wins back, with the existing `cap` as the optional cap at 1.

table: Hedges and filters
row: | `OpenRiseGivebackShareComponent` | `cap` (none), `side` ("rise") | `side` "rise": (high[t] − close[t]) / (high[t] − open[t]) when high[t] > open[t], else 0. `side` "fall": (close[t] − low[t]) / (open[t] − low[t]) when open[t] > low[t], else 0. With `cap` set, min(that, `cap`) | 0 and up, unbounded above, never negative on real bars; no direction. "rise" is 0 with the close at the high or when the bar never rose above its open, 1 with the close back at the open, and above 1 when the close ends below the open. "fall" is 0 with the close at the low or when the bar never fell below its open, 1 with the close back at the open, and above 1 when the close ends above the open. With `cap` 1 the range is 0 to 1 | graded | dimensionless ("rise": share of the bar's rise above its open given back; "fall": share of the bar's fall below its open won back) | 1 | "rise": open, high, close of bar t only. "fall": open, low, close of bar t only. A NaN in any value read gives NaN. A missing column raises. These settings raise when the component is built: `cap` set and not a number above 0, `side` other than "rise" or "fall" | stateless; the shape of the current bar only, with no lookback. `side` "rise" (default) is the original output, unchanged. "fall" is the mirror: the share of the intrabar fall below the open that the close wins back. `negate` on "rise" is not it, and no config step gives it, hence the setting. A `clip` on the output with `max` 1 gives the same as `cap` 1, so `cap` is a convenience only. It is continuous in the close. "rise" is unbounded as high[t] − open[t] nears 0 with the close below the open, and jumps to 0 at high[t] = open[t]. "fall" is unbounded as open[t] − low[t] nears 0 with the close above the open, and jumps to 0 at low[t] = open[t]. "rise" ignores the low and "fall" ignores the high; both ignore the volume. Not `UpperWickComponent`, `LowerWickComponent` or `CloseLocationInRangeComponent`, which divide by the body or the whole range. No `scaling_factor`: scale it with transforms |

```python class
class OpenRiseGivebackShareComponent(SubStrategyComponent):
    """
    How much of the bar's excursion away from its open the close takes back, on bar t:

        side = "rise" (default): x = (high[t] - close[t]) / (high[t] - open[t])  when high[t] > open[t], else 0
        side = "fall":           x = (close[t] - low[t]) / (open[t] - low[t])    when open[t] > low[t], else 0
        cap = None (default):    raw_value = x
        cap = c > 0:             raw_value = min(x, c)

    side "rise" with cap None is the original output, unchanged. side "fall" is its mirror: the share of the
    intrabar fall below the open that the close wins back.
    Range: 0 and up, unbounded above, never negative on real bars; no direction.
        "rise": 0 with the close at the high (or no rise above the open), 1 back at the open, above 1 below it.
        "fall": 0 with the close at the low (or no fall below the open), 1 back at the open, above 1 above it.
        With cap 1: 0 to 1.
    Warm-up: 1 row (bar t only).
    NaN: a NaN in any value read ("rise": open, high, close; "fall": open, low, close) gives NaN. A missing
    column raises.
    Building raises for a cap that is set and not a number above 0, or a side other than "rise" or "fall".

    WHY THIS CANNOT LEAK: it reads only the open, high (or low) and close of the last row of data, bar t,
    all known at that bar's close; no other row is read.
    """

    def __init__(self, name="OpenRiseGivebackShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        cap = self.parameters.get("cap", None)
        if cap is not None:
            if isinstance(cap, bool):
                raise ValueError(f"OpenRiseGivebackShareComponent: cap must be a number above 0, got {cap!r}")
            try:
                cap_f = float(cap)
            except (TypeError, ValueError):
                raise ValueError(f"OpenRiseGivebackShareComponent: cap must be a number above 0, got {cap!r}")
            if not cap_f > 0:
                raise ValueError(f"OpenRiseGivebackShareComponent: cap must be a number above 0, got {cap!r}")
            cap = cap_f
        self.cap = cap
        self.side = self.parameters.get("side", "rise")
        if self.side not in ("rise", "fall"):
            raise ValueError(f"OpenRiseGivebackShareComponent: side must be 'rise' or 'fall', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data['open'].iloc[-1])
        c = float(data['close'].iloc[-1])
        if self.side == "rise":
            h = float(data['high'].iloc[-1])
            if np.isnan(o) or np.isnan(h) or np.isnan(c):
                value = float("nan")
            elif h > o:
                value = (h - c) / (h - o)
            else:
                value = 0.0
        else:
            lo = float(data['low'].iloc[-1])
            if np.isnan(o) or np.isnan(lo) or np.isnan(c):
                value = float("nan")
            elif o > lo:
                value = (c - lo) / (o - lo)
            else:
                value = 0.0
        if self.cap is not None and not np.isnan(value):
            value = min(value, self.cap)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'side': self.side, 'cap': self.cap, 'value': self._raw_value}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 1
```

```python hand
def hand(df, params):
    side = params.get("side", "rise")
    cap = params.get("cap", None)
    o = float(list(df["open"])[-1])
    c = float(list(df["close"])[-1])
    if side == "rise":
        h = float(list(df["high"])[-1])
        if o != o or h != h or c != c:
            return float("nan")
        # share of the rise above the open given back by the close
        if h > o:
            x = (h - c) / (h - o)
        else:
            x = 0.0
    else:
        lo = float(list(df["low"])[-1])
        if o != o or lo != lo or c != c:
            return float("nan")
        # share of the fall below the open won back by the close
        if o > lo:
            x = (c - lo) / (o - lo)
        else:
            x = 0.0
    if cap is not None:
        cap = float(cap)
        if x > cap:
            x = cap
    return x
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "share of the bar's fall below its open that the close wins back (side=fall:+1; side=rise:-1, the share of the rise given back)"}

checks:
OpenRiseGivebackShareComponent: every check passed
the bot's suite: = 1699 passed, 16 skipped, 75 deselected, 95636 warnings in 127.82s (0:02:07) ==
