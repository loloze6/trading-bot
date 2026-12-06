"""Spec of BarsSinceLowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BarsSinceLowComponent'
SETTINGS = [{}, {"period": 30, "max_bars": 30}, {"period": 30, "max_bars": 30, "source": "close"}]


def hand(df, params):
    period = int(params.get("period", 30))
    max_bars = int(params.get("max_bars", 30))
    source = params.get("source", "low")
    values = [float(v) for v in list(df[source])]
    t = len(values) - 1
    window = []
    for i in range(t - period + 1, t + 1):
        window.append((i, values[i]))
    for _, v in window:
        if v != v:
            return float("nan")
    best_i = None
    best_v = None
    for i, v in window:
        if best_v is None or v <= best_v:
            best_v = v
            best_i = i
    k = t - best_i
    out = max_bars - k
    if out < 0:
        out = 0
    return float(out)
