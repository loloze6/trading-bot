# DaysToMonthEndComponent: night20261208_r03_run | 114-01_month-end-volume-lifts-start_1d | DaysToMonthEndComponent

## attempt 1

answer: built
class: DaysToMonthEndComponent
settings: {}
reason: No catalogue component reads the day of the month. The calendar clocks `WeekdayComponent`, `HourOfDayComponent` and `HoursToSettlementComponent` read the weekday or the hour only, and no config step derives a date from them. The measure needs only bar t's and bar t-1's timestamps, so it can be built exactly.

table: Regime measures
row: | `DaysToMonthEndComponent` | none | D = (F − d) in days, d being the UTC calendar date of the coming bar's start c = timestamp[t] + (timestamp[t] − timestamp[t-1]), and F the first day of a month at or after d (F = d when d is the 1st, else the 1st of the month after d's month); 0 when the coming bar starts on the 1st of a month | 0 to 30, integers, never negative; no direction; 0 when the coming bar is on a month's first day (bar t is the month's last day on 1d bars), 1 the day before, rising to 30 when the coming bar is on the 2nd of a 31-day month | regime measure | days | 2 | `timestamp` only (bars t and t-1). A NaN/NaT timestamp on bar t or t-1 gives NaN; a spacing not above 0 gives NaN (never on real bars) | stateless; a calendar clock known at bar t's close (no lookahead), like `WeekdayComponent`, and not a bet in itself. It falls by one per day toward the month's turn and jumps from 0 to 27..30 when the month turns. On intraday bars every coming bar dated the 1st reads 0. A rule `between` -0.5 and 0.5 selects the month's last daily bar. Naive timestamps are read as UTC; numeric timestamps are read as epoch seconds, ms, µs or ns by size. No `scaling_factor` |

```python class
class DaysToMonthEndComponent(SubStrategyComponent):
    """
    Days from the coming bar's start to the next first day of a month, on every bar:

        c = timestamp[t] + (timestamp[t] - timestamp[t-1])        (the coming bar's start, UTC)
        d = the UTC calendar date of c
        F = d if d is the 1st of its month, else the 1st of the month after d's month
        raw_value = (F - d) in days

    Range: integers 0 to 30, never negative, no direction. It reads 0 when the coming bar starts on a month's first
    day (on 1d bars: bar t is the month's last day), 1 the day before, and up to 30 (coming bar on the 2nd of a 31-day
    month). It falls by one each day toward the turn of the month.
    Warm-up: 2 rows (bar t and bar t-1).
    NaN: a NaN/NaT timestamp on bar t or t-1 gives NaN; a spacing not above 0 gives NaN (never on real bars).
    Naive timestamps are read as UTC; numeric timestamps are read as epoch seconds, ms, us or ns by size.

    WHY THIS CANNOT LEAK: it reads only the `timestamp` column of bar t and bar t-1 (the last two rows of data); the
    coming bar's start is bar t's timestamp plus one bar's spacing, known at bar t's close.
    """

    def __init__(self, name="DaysToMonthEnd", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    @staticmethod
    def _to_utc_seconds(x):
        if x is None:
            return float("nan")
        try:
            if pd.isna(x):
                return float("nan")
        except (TypeError, ValueError):
            pass
        if isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_)):
            v = float(x)
            a = abs(v)
            if a < 1e11:
                return v
            if a < 1e14:
                return v / 1e3
            if a < 1e17:
                return v / 1e6
            return v / 1e9
        ts = pd.Timestamp(x)
        if ts is pd.NaT:
            return float("nan")
        if ts.tzinfo is None:
            ts = ts.tz_localize("UTC")
        else:
            ts = ts.tz_convert("UTC")
        return ts.value / 1e9

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        ts = data["timestamp"]
        t1 = self._to_utc_seconds(ts.iloc[-1])
        t0 = self._to_utc_seconds(ts.iloc[-2])
        if np.isnan(t1) or np.isnan(t0) or not (t1 - t0) > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        c = round(t1 + (t1 - t0), 6)
        day_index = int(np.floor(c / 86400.0))
        d = pd.Timestamp(day_index * 86400, unit="s")
        if d.day == 1:
            days = 0
        else:
            if d.month == 12:
                f = pd.Timestamp(year=d.year + 1, month=1, day=1)
            else:
                f = pd.Timestamp(year=d.year, month=d.month + 1, day=1)
            days = int((f - d).days)
        self._raw_value = float(days)
        self.confidence = 1.0
        self.debug_info = {"coming_bar_date": str(d.date()), "days_to_month_turn": days}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 2
```

```python hand
def hand(df, params):
    import datetime
    stamps = list(df["timestamp"])
    if len(stamps) < 2:
        return 0.0

    def secs(x):
        if x is None:
            return float("nan")
        if isinstance(x, bool):
            return float("nan")
        if isinstance(x, (int, float)) or type(x).__name__.startswith(("int", "float")):
            v = float(x)
            if v != v:
                return float("nan")
            a = abs(v)
            if a < 1e11:
                return v
            if a < 1e14:
                return v / 1e3
            if a < 1e17:
                return v / 1e6
            return v / 1e9
        if isinstance(x, datetime.datetime):
            if str(x) == "NaT":
                return float("nan")
            if x.tzinfo is None:
                x = x.replace(tzinfo=datetime.timezone.utc)
            epoch = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)
            delta = x - epoch
            return delta.days * 86400.0 + delta.seconds + delta.microseconds / 1e6
        return float("nan")

    a = secs(stamps[-2])
    b = secs(stamps[-1])
    if a != a or b != b or not (b - a) > 0:
        return float("nan")
    c = round(b + (b - a), 6)
    day_number = int(c // 86400)
    d = datetime.date(1970, 1, 1) + datetime.timedelta(days=day_number)
    if d.day == 1:
        return 0.0
    if d.month == 12:
        first = datetime.date(d.year + 1, 1, 1)
    else:
        first = datetime.date(d.year, d.month + 1, 1)
    return float((first - d).days)
```

classing: {"information": "calendar", "reading": "time", "source_of_return": "seasonality", "direction": 0, "signal_form": "", "method": "one rule", "why": "days from the coming bar's UTC date to the next first day of a month (0 when the coming bar opens a month)"}

checks:
DaysToMonthEndComponent: every check passed
the bot's suite: = 1826 passed, 16 skipped, 75 deselected, 97237 warnings in 402.21s (0:06:42) ==
