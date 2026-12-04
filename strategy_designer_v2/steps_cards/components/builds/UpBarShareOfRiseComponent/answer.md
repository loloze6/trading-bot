# UpBarShareOfRiseComponent: loop20261203b_r08_run | 107-03_unusual-up-day-share-rise_1d | UpCloseShareExcessComponent

## attempt 1

answer: built
class: UpBarShareOfRiseComponent
settings: {"period": 20, "gate": "none", "form": "excess", "long_period": 90}
reason: `UpBarShareOfRiseComponent` with `gate` "none" already computes the share of up closes. The wish sets that share against its own long-window share, which is the same measure against another base. That base takes the place of the 0.5 that "centred" subtracts, so it is a new value of `form` ("excess") with a new `long_period`. No config step subtracts one component's output from another, so nothing gives it today.

table: Regime measures
row: | `UpBarShareOfRiseComponent` | `period` (6), `gate` ("rise"), `form` ("share"), `long_period` (90) | u(p) = (number of bars i in t-p+1 .. t with close[i] > close[i-1]) / p. `gate` "rise": u(`period`) when close[t] > close[t-`period`], else 0. `gate` "none": u(`period`) with `form` "share", u(`period`) − 0.5 with `form` "centred", u(`period`) − u(`long_period`) with `form` "excess". With `period` 20, "none", "excess", `long_period` 90: (up closes among bars t-19 .. t) / 20 − (up closes among bars t-89 .. t) / 90 | "rise": 0, or 1/`period` to 1, never negative, no direction. "none", "share": 0 to 1, never negative, grows with each further up close. "none", "centred": −0.5 to +0.5, signed. "none", "excess": −(1 − `period`/`long_period`) to +(1 − `period`/`long_period`) (−0.778 to +0.778 at the wished settings), signed. It is 0 when the recent share equals the long one, positive and growing as the recent bars close up more often than the long window, and negative when they close up less often | graded | dimensionless (share of the window's bars; "centred": minus 0.5; "excess": minus the long window's share) | `period` + 1 (7); `long_period` + 1 with "excess" (91 at the wished settings) | closes only (the last warmup rows). A NaN close among them gives NaN. These settings raise when the component is built: `period` < 2, `gate` other than "rise" or "none", `form` other than "share", "centred" or "excess", `form` "centred" or "excess" with `gate` "rise", `long_period` < 2, `long_period` <= `period` with "excess" | stateless. `gate` "rise" with `form` "share" (the defaults) is the original output, unchanged, and so are "none" with "share" or "centred". `long_period` is read only by "excess". "excess" subtracts the long window's own share of up closes (the short window lies inside the long one), and no config step subtracts one component from another, hence the value. A flat bar (equal close) is not an up bar. The value steps as bars enter or leave either window. It counts bars, not the sizes of the moves. On 1d bars the wished settings give the share of up days over the last 20 days minus that over the last 90. No `scaling_factor`: scale it with transforms |

```python class
class UpBarShareOfRiseComponent(SubStrategyComponent):
    """
    Share of up closes over a window, on every bar:

        u(p) = (number of bars i in t-p+1 .. t with close[i] > close[i-1]) / p     (bar t included)
        gate = "rise" (default): raw_value = u(period) when close[t] > close[t-period], else 0
        gate = "none", form = "share" (default):  raw_value = u(period)
        gate = "none", form = "centred":          raw_value = u(period) - 0.5
        gate = "none", form = "excess":           raw_value = u(period) - u(long_period)

    With period 20, gate "none", form "excess", long_period 90:
        (up closes among bars t-19 .. t) / 20 - (up closes among bars t-89 .. t) / 90.

    Range & sign: "rise" is 0, or 1/period to 1, with no direction. "none"/"share" runs 0 to 1. "none"/"centred" runs
    -0.5 to +0.5, signed. "none"/"excess" runs -(1 - period/long_period) to +(1 - period/long_period), signed: 0 when
    the recent share equals the long one, and it grows as the recent bars close up more often. A flat bar is not an up bar.
    The defaults, and "none" with "share" or "centred", are the original outputs, unchanged. long_period is read only
    by "excess".
    Warm-up: period + 1 rows (long_period + 1 with "excess"), bar t included.
    NaN: a NaN close among the rows read gives NaN.
    Building the component raises for period < 2, a gate other than "rise" or "none", a form other than "share",
    "centred" or "excess", form "centred" or "excess" with gate "rise", long_period < 2, or long_period <= period with
    "excess".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows (long_period + 1 with
    "excess") of data, ending at bar t (the last row); a bar's close is known at its close.
    """

    def __init__(self, name="UpBarShareOfRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        if self.period < 2:
            raise ValueError(f"UpBarShareOfRiseComponent: period must be >= 2, got {self.period}")
        self.gate = self.parameters.get("gate", "rise")
        if self.gate not in ("rise", "none"):
            raise ValueError(f"UpBarShareOfRiseComponent: gate must be 'rise' or 'none', got {self.gate!r}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred", "excess"):
            raise ValueError(
                f"UpBarShareOfRiseComponent: form must be 'share', 'centred' or 'excess', got {self.form!r}")
        if self.form in ("centred", "excess") and self.gate == "rise":
            raise ValueError(f"UpBarShareOfRiseComponent: form {self.form!r} needs gate 'none'")
        self.long_period = int(self.parameters.get("long_period", 90))
        if self.long_period < 2:
            raise ValueError(f"UpBarShareOfRiseComponent: long_period must be >= 2, got {self.long_period}")
        if self.form == "excess" and self.long_period <= self.period:
            raise ValueError(
                f"UpBarShareOfRiseComponent: long_period must be above period with form 'excess', "
                f"got {self.long_period} <= {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        w = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(w).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        up = w[1:] > w[:-1]
        u = float(up[-self.period:].sum()) / self.period
        if self.gate == "rise":
            value = u if w[-1] > w[-1 - self.period] else 0.0
        elif self.form == "centred":
            value = u - 0.5
        elif self.form == "excess":
            u_long = float(up[-self.long_period:].sum()) / self.long_period
            value = u - u_long
            self.debug_info['long_share'] = u_long
        else:
            value = u
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info.update({'share': u, 'gate': self.gate, 'form': self.form})

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.form == "excess":
            return self.long_period + 1
        return self.period + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 6))
    gate = params.get("gate", "rise")
    form = params.get("form", "share")
    L = int(params.get("long_period", 90))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = L + 1 if form == "excess" else p + 1
    for k in range(need):
        x = c[t - k]
        if x != x:
            return float("nan")

    def share(m):
        count = 0
        for i in range(t - m + 1, t + 1):
            if c[i] > c[i - 1]:
                count += 1
        return count / float(m)

    u = share(p)
    if gate == "rise":
        return u if c[t] > c[t - p] else 0.0
    if form == "centred":
        return u - 0.5
    if form == "excess":
        return u - share(L)
    return u
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "share of up closes over the last 20 bars minus that share over the last 90 bars"}

checks:
the standard checks:
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 275, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 265, in main
    fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 210, in check_new_setting
    a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 166, in values_on
    c = cls(parameters=dict(params))
  File "old_strategy_components.py", line 11343, in __init__
ValueError: UpBarShareOfRiseComponent: form must be 'share' or 'centred', got 'excess'

## attempt 2

answer: built
class: UpBarShareOfRiseComponent
settings: {"period": 20, "gate": "none", "form": "share", "long_period": 90}
reason: `UpBarShareOfRiseComponent` already computes the share of up closes over the last `period` bars, and the wished measure is that same share taken against another base, its share over a longer window. It has no setting that subtracts a longer window's share. A new value of `form` cannot be checked because the old class refuses it, so the class is written again with a new setting, `long_period`, whose default (none) keeps today's output exactly.

table: Directional components
row: | `UpBarShareOfRiseComponent` | `period` (6), `gate` ("rise"), `form` ("share"), `long_period` (none) | u = (number of bars i in t-`period`+1 .. t with close[i] > close[i-1]) / `period`. `gate` "rise": u when close[t] > close[t-`period`], else 0. `gate` "none": u with `form` "share", or u − 0.5 with `form` "centred". With `long_period` set (only with `gate` "none" and `form` "share"): u − v, where v = (number of bars i in t-`long_period`+1 .. t with close[i] > close[i-1]) / `long_period`, bar t included in both. With `period` 20, `long_period` 90: share of up closes over bars t-19 .. t minus the share over bars t-89 .. t | "rise": 0, or 1/`period` to 1, never negative, no direction. "none", "share": 0 to 1. "none", "centred": −0.5 to +0.5, signed. With `long_period`: signed, −(1 − `period`/`long_period`) to +(1 − `period`/`long_period`) (−7/9 to +7/9 at the wished settings), because the short window lies inside the long one. It is 0 when the recent share equals the long share and grows as the recent share rises above it. Steps of 1/`period` and 1/`long_period` | graded | dimensionless (share of the window's bars; "centred": minus 0.5; with `long_period`: difference of two shares) | `period` + 1 (7); `long_period` + 1 with `long_period` set (91 at the wished settings) | closes only (last (warmup) rows). A NaN close among them gives NaN. These settings raise when the component is built: `period` < 2, `gate` other than "rise" or "none", `form` other than "share" or "centred", `form` "centred" with `gate` "rise", `long_period` set and not an integer > `period`, `long_period` set with `gate` other than "none" or `form` other than "share" | stateless. `long_period` none (default) leaves every earlier output unchanged. `long_period` sets the recent share against the coin's own longer-run share of up closes instead of a fixed 0.5. No config step subtracts another window's value, hence the setting. A flat bar (equal close) is not an up bar. The value steps as bars enter or leave either window. On 1d bars the wished settings give the share of up days over the last 20 days minus the share over the last 90. No `scaling_factor`: scale it with transforms |

```python class
class UpBarShareOfRiseComponent(SubStrategyComponent):
    """
    Share of up closes in a window, gated or centred, or set against a longer window's share:

        up[i] = 1 if close[i] > close[i-1] else 0
        u = sum(up[i], i = t-period+1 .. t) / period                      (bar t included)
        gate "rise" (default), form "share": raw = u if close[t] > close[t-period] else 0
        gate "none", form "share":           raw = u
        gate "none", form "centred":         raw = u - 0.5
        long_period set (gate "none", form "share" only):
            v = sum(up[i], i = t-long_period+1 .. t) / long_period          (bar t included)
            raw = u - v

    Range: "rise": 0, or 1/period to 1. "none", "share": 0 to 1. "centred": -0.5 to +0.5.
    With long_period: signed, -(1 - period/long_period) to +(1 - period/long_period); 0 when the recent share
    equals the long share, growing as the recent share rises above it.
    Warm-up: period + 1 rows; long_period + 1 rows with long_period set.
    NaN: a NaN close among the rows read gives NaN.
    long_period none (default) keeps every earlier output exactly.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows of data, the last row
    being bar t; no row after t exists in data.
    """

    def __init__(self, name="UpBarShareOfRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        if self.period < 2:
            raise ValueError(f"UpBarShareOfRiseComponent: period must be >= 2, got {self.period}")
        self.gate = self.parameters.get("gate", "rise")
        if self.gate not in ("rise", "none"):
            raise ValueError(f"UpBarShareOfRiseComponent: gate must be 'rise' or 'none', got {self.gate!r}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred"):
            raise ValueError(f"UpBarShareOfRiseComponent: form must be 'share' or 'centred', got {self.form!r}")
        if self.form == "centred" and self.gate == "rise":
            raise ValueError("UpBarShareOfRiseComponent: form 'centred' needs gate 'none'")
        lp = self.parameters.get("long_period", None)
        if lp is None:
            self.long_period = None
        else:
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
            self.long_period = lp_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        w = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(w).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        up = (w[1:] > w[:-1]).astype(float)
        u = float(up[-self.period:].sum()) / self.period
        if self.long_period is not None:
            v = float(up[-self.long_period:].sum()) / self.long_period
            self._raw_value = float(u - v)
            self.debug_info = {"short_share": u, "long_share": v}
        elif self.gate == "rise":
            self._raw_value = float(u) if w[-1] > w[-1 - self.period] else 0.0
            self.debug_info = {"share": u}
        elif self.form == "centred":
            self._raw_value = float(u - 0.5)
            self.debug_info = {"share": u}
        else:
            self._raw_value = float(u)
            self.debug_info = {"share": u}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.long_period is not None:
            return self.long_period + 1
        return self.period + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 6))
    gate = params.get("gate", "rise")
    form = params.get("form", "share")
    lp = params.get("long_period", None)
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = (int(lp) if lp is not None else p) + 1
    for k in range(need):
        if c[t - k] != c[t - k]:
            return float("nan")

    def share(m):
        count = 0
        for i in range(t - m + 1, t + 1):
            if c[i] > c[i - 1]:
                count += 1
        return count / m

    u = share(p)
    if lp is not None:
        return u - share(int(lp))
    if gate == "rise":
        return u if c[t] > c[t - p] else 0.0
    if form == "centred":
        return u - 0.5
    return u
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "share of up closes over the last 20 bars minus the share over the last 90 (long_period=set: recent share against its own longer-run share)"}

checks:
UpBarShareOfRiseComponent: every check passed
the bot's suite: = 1704 passed, 16 skipped, 75 deselected, 95636 warnings in 192.53s (0:03:12) ==
