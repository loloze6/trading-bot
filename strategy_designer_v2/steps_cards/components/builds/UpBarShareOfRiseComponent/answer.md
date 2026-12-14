# UpBarShareOfRiseComponent: night20261210_c2c_run | 123-02_lower-highs-count-weekly-fall_1d | LowerHighCountComponent

## attempt 1

answer: built
class: UpBarShareOfRiseComponent
settings: {"period": 10, "gate": "none", "form": "share", "side": "down", "source": "high"}
reason: The wished count of lower highs in the last 10 bars is the measure `UpBarShareOfRiseComponent` already computes: the share of the window's bars that moved to one side, here moved by its constant window. That class reads only closes and counts only rises, and no config step changes the column or the side, because `negate` on the up share is not the down share when ties occur. So the whole class is written again with `source` and `side` settings whose defaults ("close", "up") keep today's output exactly; the 0-to-10 count is this share times 10, which a `scale` transform gives.

table: Directional components
row: | `UpBarShareOfRiseComponent` | `period` (6), `gate` ("rise"), `form` ("share"), `long_period` (none), `source` ("close"), `side` ("up") | X = close (`source` "close") or high (`source` "high"). A bar i moves when X[i] > X[i-1] (`side` "up") or X[i] < X[i-1] (`side` "down"). u = (number of moving bars i in t-`period`+1 .. t) / `period`. `gate` "rise": u when close[t] > close[t-`period`], else 0. `gate` "none": u with `form` "share", or u − 0.5 with `form` "centred". With `long_period` set (only with `gate` "none" and `form` "share"): u − v, where v = (number of moving bars i in t-`long_period`+1 .. t) / `long_period`, bar t included in both. With `period` 10, "none", "share", "high", "down": (number of bars i in t-9 .. t with high[i] < high[i-1]) / 10 | "rise": 0, or 1/`period` to 1, never negative, no direction. "none", "share": 0 to 1. "none", "centred": −0.5 to +0.5, signed. With `long_period`: signed, −(1 − `period`/`long_period`) to +(1 − `period`/`long_period`), 0 when the recent share equals the long share. Steps of 1/`period` (and 1/`long_period`). "up" grows with a rise and "down" grows with a fall | graded | dimensionless (share of the window's bars; "centred": minus 0.5; with `long_period`: difference of two shares) | `period` + 1 (7); `long_period` + 1 with `long_period` set | The `source` column only (close, or high with "high"), over the last (warmup) rows. A NaN among them gives NaN. These settings raise when the component is built: `period` < 2, `gate` other than "rise" or "none", `form` other than "share" or "centred", `form` "centred" with `gate` "rise", `long_period` set and not an integer > `period`, `long_period` set with `gate` other than "none" or `form` other than "share", `source` other than "close" or "high", `side` other than "up" or "down", `gate` "rise" with `source` other than "close" or `side` other than "up" | stateless. `source` "close" with `side` "up" (the defaults) leaves every earlier output unchanged. `side` "down" counts the bars that moved down. `negate` on "up" is not it, because a flat bar is on neither side, and no config step gives it, hence the setting. `source` "high" counts moves of the highs, for example lower highs with "down". No config step changes the column read, hence that setting. An equal value (a flat bar) is not a move. The value steps as bars enter or leave either window. On 1d bars the wished settings give the share of the last 10 days whose high was below the prior day's high; times 10 (a `scale` transform) it is the count of lower highs. No `scaling_factor`: scale it with transforms |

```python class
class UpBarShareOfRiseComponent(SubStrategyComponent):
    """
    Share of the window's bars that moved to one side, on every bar:

        X = close (source "close", default) or high (source "high")
        bar i moves: X[i] > X[i-1] (side "up", default) or X[i] < X[i-1] (side "down")
        u = (number of moving bars i in t-period+1 .. t) / period
        gate "rise" (default): raw_value = u when close[t] > close[t-period], else 0
        gate "none":           raw_value = u (form "share") or u - 0.5 (form "centred")
        long_period set (gate "none", form "share" only):
                               raw_value = u - v, v = (number of moving bars i in t-long_period+1 .. t) / long_period

    With period 10, gate "none", source "high", side "down": the share of the last 10 bars whose high is below the
    prior bar's high (times 10: the count of lower highs).
    Range: "rise": 0, or 1/period to 1. "none" "share": 0 to 1. "centred": -0.5 to +0.5. With long_period:
    -(1 - period/long_period) to +(1 - period/long_period). Never negative except "centred" and long_period; no
    direction of its own: "up" grows with a rise, "down" with a fall. A flat bar (equal value) is not a move.
    source "close" with side "up" (the defaults) leaves every earlier output unchanged.
    Warm-up: period + 1 rows (long_period + 1 with long_period set), bar t included.
    NaN: a NaN in the source column among the last (warm-up) rows gives NaN.
    Building the component raises for period < 2, an unknown gate, form, source or side, form "centred" with gate
    "rise", a long_period that is not an integer > period or that is set with gate other than "none" or form other
    than "share", and gate "rise" with source other than "close" or side other than "up".

    WHY THIS CANNOT LEAK: it reads only the `close` (or `high`) column of the last (warm-up) rows up to and including
    bar t, the last row of data; a bar's close and high are known at that bar's close.
    """

    def __init__(self, name="UpBarShareOfRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 6)
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"UpBarShareOfRiseComponent: period must be an integer >= 2, got {p!r}")
        if p_int != p or p_int < 2:
            raise ValueError(f"UpBarShareOfRiseComponent: period must be an integer >= 2, got {p!r}")
        self.period = p_int
        self.gate = self.parameters.get("gate", "rise")
        if self.gate not in ("rise", "none"):
            raise ValueError(f"UpBarShareOfRiseComponent: gate must be 'rise' or 'none', got {self.gate!r}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred"):
            raise ValueError(f"UpBarShareOfRiseComponent: form must be 'share' or 'centred', got {self.form!r}")
        if self.form == "centred" and self.gate == "rise":
            raise ValueError("UpBarShareOfRiseComponent: form 'centred' needs gate 'none'")
        lp = self.parameters.get("long_period", None)
        if lp is not None:
            if isinstance(lp, bool):
                raise ValueError(f"UpBarShareOfRiseComponent: long_period must be an integer > period, got {lp!r}")
            try:
                lp_int = int(lp)
            except (TypeError, ValueError):
                raise ValueError(f"UpBarShareOfRiseComponent: long_period must be an integer > period, got {lp!r}")
            if lp_int != lp or lp_int <= self.period:
                raise ValueError(f"UpBarShareOfRiseComponent: long_period must be an integer > period, got {lp!r}")
            if self.gate != "none" or self.form != "share":
                raise ValueError("UpBarShareOfRiseComponent: long_period needs gate 'none' and form 'share'")
            lp = lp_int
        self.long_period = lp
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"UpBarShareOfRiseComponent: source must be 'close' or 'high', got {self.source!r}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"UpBarShareOfRiseComponent: side must be 'up' or 'down', got {self.side!r}")
        if self.gate == "rise" and (self.source != "close" or self.side != "up"):
            raise ValueError("UpBarShareOfRiseComponent: gate 'rise' needs source 'close' and side 'up'")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        x = data[self.source].astype(float).to_numpy()[-n:]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'nan': True}
            return
        if self.side == "up":
            moved = x[1:] > x[:-1]
        else:
            moved = x[1:] < x[:-1]
        u = float(moved[-self.period:].sum()) / self.period
        if self.gate == "rise":
            value = u if x[-1] > x[-1 - self.period] else 0.0
        elif self.long_period is not None:
            v = float(moved[-self.long_period:].sum()) / self.long_period
            value = u - v
        elif self.form == "centred":
            value = u - 0.5
        else:
            value = u
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'share': u, 'source': self.source, 'side': self.side, 'gate': self.gate}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.long_period is not None:
            return self.long_period + 1
        return self.period + 1
```

```python hand
def hand(df, params):
    period = int(params.get("period", 6))
    gate = params.get("gate", "rise")
    form = params.get("form", "share")
    long_period = params.get("long_period", None)
    source = params.get("source", "close")
    side = params.get("side", "up")
    xs = [float(v) for v in list(df[source])]
    t = len(xs) - 1
    need = (int(long_period) if long_period is not None else period) + 1
    for k in range(need):
        val = xs[t - k]
        if val != val:
            return float("nan")

    def moves(i):
        if side == "up":
            return xs[i] > xs[i - 1]
        return xs[i] < xs[i - 1]

    def share(p):
        count = 0
        for i in range(t - p + 1, t + 1):
            if moves(i):
                count = count + 1
        return count / p

    u = share(period)
    if gate == "rise":
        if xs[t] > xs[t - period]:
            return u
        return 0.0
    if long_period is not None:
        return u - share(int(long_period))
    if form == "centred":
        return u - 0.5
    return u
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "share of the last 10 bars whose high fell below the prior bar's high (side=down:-1, source high); grows with a fall"}

checks:
UpBarShareOfRiseComponent: every check passed
the bot's suite: = 1830 passed, 16 skipped, 75 deselected, 97237 warnings in 481.30s (0:08:01) ==
