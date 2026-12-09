"""Spec of DayOfMonthComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'DayOfMonthComponent'
SETTINGS = [{}]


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
