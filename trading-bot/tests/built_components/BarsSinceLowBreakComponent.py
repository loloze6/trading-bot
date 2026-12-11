"""Spec of BarsSinceLowBreakComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BarsSinceLowBreakComponent'
SETTINGS = [{}, {"period": 20, "max_bars": 120}]


def hand(df, params):
    p = int(params.get("period", 20))
    m = int(params.get("max_bars", 120))
    close = [float(x) for x in list(df["close"])]
    low = [float(x) for x in list(df["low"])]
    t = len(close) - 1
    for j in range(t - m + 1, t + 1):
        if close[j] != close[j]:
            return float("nan")
    for j in range(t - m - p + 1, t):
        if low[j] != low[j]:
            return float("nan")

    def is_break(j):
        floor = low[j - p]
        for q in range(j - p, j):
            if low[q] < floor:
                floor = low[q]
        return close[j] < floor

    # first bar of the run of breaks ending at t
    r = t + 1
    while r - 1 >= t - m + 1 and is_break(r - 1):
        r = r - 1
    # most recent break before r, within the bars we may look at
    j = r - 1
    while j >= t - m + 1:
        if is_break(j):
            return float(min(t - j, m))
        j = j - 1
    return float(m)
