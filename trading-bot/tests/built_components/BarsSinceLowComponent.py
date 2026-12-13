"""Spec of BarsSinceLowComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'BarsSinceLowComponent'
SETTINGS = [{}, {"period": 30, "max_bars": 30}, {"period": 30, "max_bars": 30, "source": "close"}, {"period": 60, "max_bars": 3, "source": "close", "extreme": "high", "form": "age"}]


def hand(df, params):
    period = int(params.get("period", 30))
    max_bars = int(params.get("max_bars", 30))
    source = params.get("source", "low")
    extreme = params.get("extreme", "low")
    form = params.get("form", "countdown")
    xs = [float(v) for v in list(df[source])]
    t = len(xs) - 1
    # walk back from bar t; the first bar met holding the extreme is the most recent one
    best_val = None
    best_bar = None
    for i in range(t, t - period, -1):
        v = xs[i]
        if v != v:
            return float("nan")
        if best_val is None:
            best_val, best_bar = v, i
        elif extreme == "low" and v < best_val:
            best_val, best_bar = v, i
        elif extreme == "high" and v > best_val:
            best_val, best_bar = v, i
    k = t - best_bar
    if form == "age":
        return float(k - max_bars) if k > max_bars else 0.0
    return float(max_bars - k) if max_bars > k else 0.0
