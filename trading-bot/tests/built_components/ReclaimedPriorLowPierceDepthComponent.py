"""Spec of ReclaimedPriorLowPierceDepthComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'ReclaimedPriorLowPierceDepthComponent'
SETTINGS = [{}, {"period": 30}, {"period": 20, "base": "mean_bar_range"}]


def hand(df, params):
    p = int(params.get("period", 30))
    base = params.get("base", "percent")
    lows = [float(x) for x in list(df["low"])]
    highs = [float(x) for x in list(df["high"])]
    closes = [float(x) for x in list(df["close"])]
    t = len(closes) - 1
    # prior bars t-p .. t-1
    prior_idx = [t - k for k in range(1, p + 1)]
    read = [lows[i] for i in prior_idx] + [lows[t], closes[t]]
    if base == "mean_bar_range":
        read = read + [highs[i] for i in prior_idx]
    for x in read:
        if x != x:
            return float("nan")
    L = lows[prior_idx[0]]
    for i in prior_idx:
        if lows[i] < L:
            L = lows[i]
    if not L > 0:
        return float("nan")
    if closes[t] >= L:
        depth = L - lows[t]
        if depth < 0:
            depth = 0.0
    else:
        depth = 0.0
    if base == "percent":
        return depth / L * 100.0
    total = 0.0
    for i in prior_idx:
        total = total + (highs[i] - lows[i])
    B = total / p
    if not B > 0:
        return 0.0
    return depth / B
