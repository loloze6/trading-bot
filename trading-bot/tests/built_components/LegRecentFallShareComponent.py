"""Spec of LegRecentFallShareComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LegRecentFallShareComponent'
SETTINGS = [{}, {"period": 60, "recent": 3}]


def hand(df, params):
    period = int(params.get("period", 60))
    recent = int(params.get("recent", 3))
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    need = max(period, recent + 1)
    for k in range(need):
        x = closes[t - k]
        if x != x:
            return float("nan")
    # highest close of bars t-period+1 .. t, most recent on a tie
    j = t
    best = closes[t]
    for i in range(t, t - period, -1):
        if closes[i] > best:
            best = closes[i]
            j = i
    high = closes[j]
    if not closes[t] < high:
        return 0.0
    fall = closes[t - recent] - closes[t]
    if fall < 0:
        fall = 0.0
    share = fall / (high - closes[t])
    if share > 1.0:
        share = 1.0
    return share
