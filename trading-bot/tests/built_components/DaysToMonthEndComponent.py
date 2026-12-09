"""Spec of DaysToMonthEndComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'DaysToMonthEndComponent'
SETTINGS = [{}]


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
