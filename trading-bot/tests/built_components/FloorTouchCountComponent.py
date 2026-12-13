"""Spec of FloorTouchCountComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'FloorTouchCountComponent'
SETTINGS = [{}, {"period": 20, "band": 1.0, "gate": "none"}]


def hand(df, params):
    period = int(params.get("period", 20))
    band = float(params.get("band", 1.0))
    gate = params.get("gate", "none")
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    t = len(lows) - 1
    idx = list(range(t - period, t))
    for i in idx:
        if lows[i] != lows[i] or closes[i] != closes[i]:
            return float("nan")
    floor = lows[idx[0]]
    for i in idx:
        if lows[i] < floor:
            floor = lows[i]
    if not floor > 0:
        return float("nan")
    count = 0
    for i in idx:
        if (lows[i] - floor) / floor * 100.0 <= band and closes[i] > floor:
            count = count + 1
    if gate == "break":
        c = closes[t]
        if c != c:
            return float("nan")
        return float(count) if c < floor else 0.0
    return float(count)
