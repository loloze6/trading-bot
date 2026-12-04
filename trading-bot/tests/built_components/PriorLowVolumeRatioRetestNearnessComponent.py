"""Spec of PriorLowVolumeRatioRetestNearnessComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'PriorLowVolumeRatioRetestNearnessComponent'
SETTINGS = [{}, {"period": 30, "volume_period": 20, "band": 2.0}]


def hand(df, params):
    period = int(params.get("period", 30))
    vp = int(params.get("volume_period", 20))
    band = float(params.get("band", 2.0))
    lows = [float(x) for x in list(df["low"])]
    closes = [float(x) for x in list(df["close"])]
    vols = [float(x) for x in list(df["volume"])]
    t = len(lows) - 1
    # prior low over bars t-period .. t-1
    for i in range(t - period, t):
        if lows[i] != lows[i]:
            return float("nan")
    c = closes[t]
    if c != c:
        return float("nan")
    level = lows[t - period]
    for i in range(t - period, t):
        if lows[i] < level:
            level = lows[i]
    j = None
    for i in range(t - period, t):
        if lows[i] == level:
            j = i  # keep the most recent
    # base volume: bars j-vp+1 .. j
    total = 0.0
    for k in range(j - vp + 1, j + 1):
        if vols[k] != vols[k]:
            return float("nan")
        total = total + vols[k]
    if not level > 0:
        return float("nan")
    mean_base = total / vp
    if not mean_base > 0:
        return float("nan")
    heavy = vols[j] / mean_base
    if c < level * (1.0 - band / 100.0):
        return 0.0
    d = abs(c - level) / level * 100.0
    return heavy * (1.0 / (1.0 + d))
