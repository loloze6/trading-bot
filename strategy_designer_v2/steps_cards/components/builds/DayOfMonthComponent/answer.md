# DayOfMonthComponent: night20261208_r03_run | 114-02_month-start-volume-lifts-price_1d | DayOfMonthComponent

## attempt 1

answer: built
class: DayOfMonthComponent
settings: {}
reason: No component gives the calendar day of the current bar. `DaysToMonthEndComponent` counts the days from the coming bar to the next 1st, and that count depends on the month's length, so no fixed threshold on it selects "bar t is the 1st". The day of the month is its own calendar measure, so a new class computes it, with no setting needed.

table: Regime measures
row: | `DayOfMonthComponent` | none | d, the UTC calendar day of the month (1 to 31) of the current bar's timestamp, timestamp[t] | 1 to 31, integers, never negative; no direction; rises by one each day and returns to 1 when a month starts | regime measure | day of the month (UTC) | 1 | `timestamp` only (bar t). A NaN/NaT timestamp on bar t gives NaN | stateless; a calendar clock known at bar t's close (no lookahead), like `WeekdayComponent`, and not a bet in itself. It reads the current bar's own date, not the coming bar's, unlike `WeekdayComponent`, `HourOfDayComponent` and `DaysToMonthEndComponent`. A rule `between` 0.5 and 1.5 selects bars stamped on the 1st of a month (on 1d bars, the month's first daily bar). On intraday bars every bar dated the 1st reads 1. Naive timestamps are read as UTC; numeric timestamps are read as epoch seconds, ms, µs or ns by size. It jumps from 28..31 to 1 when a month starts, so it belongs in regime rules. No `scaling_factor` |

```python class
class DayOfMonthComponent(SubStrategyComponent):
    """
    The UTC calendar day of the month of the current bar:

        raw_value = d, the day (1 to 31) of timestamp[t] read in UTC

    Range: integers 1 to 31, never negative, no direction. It rises by one each day and returns to 1 when a month
    starts. A rule `between` 0.5 and 1.5 selects the bars dated the 1st of a month.
    Warm-up: 1 row (bar t).
    Timestamps: naive timestamps are read as UTC, aware ones are converted to UTC. Numeric timestamps are read as
    epoch seconds, ms, us or ns by their size (below 1e11 seconds, below 1e14 ms, below 1e17 us, else ns).
    NaN: a NaN, NaT or None timestamp on bar t gives NaN. A missing `timestamp` column raises.

    WHY THIS CANNOT LEAK: it reads only the `timestamp` of bar t, the last row of data, which is known at that
    bar's close; no other row and no later row is read.
    """

    def __init__(self, name="DayOfMonth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    @staticmethod
    def _utc_day(ts):
        if ts is None:
            return float("nan")
        try:
            if pd.isna(ts):
                return float("nan")
        except (TypeError, ValueError):
            pass
        if isinstance(ts, (bool, np.bool_)):
            return float("nan")
        if isinstance(ts, (int, float, np.integer, np.floating)):
            v = float(ts)
            a = abs(v)
            if a < 1e11:
                unit = "s"
            elif a < 1e14:
                unit = "ms"
            elif a < 1e17:
                unit = "us"
            else:
                unit = "ns"
            stamp = pd.to_datetime(v, unit=unit, utc=True)
        else:
            stamp = pd.Timestamp(ts)
            if stamp is pd.NaT:
                return float("nan")
            if stamp.tzinfo is None:
                stamp = stamp.tz_localize("UTC")
            else:
                stamp = stamp.tz_convert("UTC")
        return float(stamp.day)

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        ts = data['timestamp'].iloc[-1]
        day = self._utc_day(ts)
        self._raw_value = float(day)
        self.confidence = 1.0
        self.debug_info = {'timestamp': str(ts), 'day_of_month': day}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 1
```

```python hand
def hand(df, params):
    import datetime
    ts = list(df["timestamp"])[-1]
    if ts is None:
        return float("nan")
    try:
        if ts != ts:
            return float("nan")
    except Exception:
        pass
    utc = datetime.timezone.utc
    if isinstance(ts, bool):
        return float("nan")
    if isinstance(ts, (int, float)) or type(ts).__name__.startswith(("int", "float")):
        v = float(ts)
        a = abs(v)
        if a < 1e11:
            sec = v
        elif a < 1e14:
            sec = v / 1e3
        elif a < 1e17:
            sec = v / 1e6
        else:
            sec = v / 1e9
        return float(datetime.datetime.fromtimestamp(sec, tz=utc).day)
    if isinstance(ts, str):
        ts = datetime.datetime.fromisoformat(ts)
    if hasattr(ts, "to_pydatetime"):
        ts = ts.to_pydatetime()
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=utc)
    else:
        ts = ts.astimezone(utc)
    return float(ts.day)
```

classing: {"information": "calendar", "reading": "time", "source_of_return": "seasonality", "direction": 0, "signal_form": "", "method": "one rule", "why": "the UTC day of the month (1 to 31) of the current bar's timestamp"}

checks:
DayOfMonthComponent: every check passed
the bot's suite: = 1828 passed, 16 skipped, 75 deselected, 97237 warnings in 387.56s (0:06:27) ==
