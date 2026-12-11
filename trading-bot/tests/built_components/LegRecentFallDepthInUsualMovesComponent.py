"""Spec of LegRecentFallDepthInUsualMovesComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LegRecentFallDepthInUsualMovesComponent'
SETTINGS = [{}, {"period": 60, "recent": 3, "window": 60}]


def hand(df, params):
    period = int(params.get("period", 60))
    recent = int(params.get("recent", 3))
    window = int(params.get("window", 60))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(period, recent + 1, window + recent)
    rows = c[t - need + 1:]
    for x in rows:
        if x != x or not x > 0:
            return float("nan")
    # highest close of the last `period` bars, bar t included
    H = c[t]
    for k in range(period):
        if c[t - k] > H:
            H = c[t - k]
    # usual `recent`-bar move: mean absolute overlapping return over the last `window` bars
    total = 0.0
    for k in range(window):
        i = t - k
        total = total + abs(c[i] / c[i - recent] - 1.0)
    m = total / window
    if not c[t] < H:
        return 0.0
    if not m > 0:
        return 0.0
    leg = H - c[t]
    last_fall = c[t - recent] - c[t]
    if last_fall < 0:
        last_fall = 0.0
    share = last_fall / leg
    if share > 1.0:
        share = 1.0
    return share * (leg / H) / m
