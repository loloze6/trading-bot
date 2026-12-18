"""Spec of LeadersMoveComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'LeadersMoveComponent'
SETTINGS = [{}, {"period": 20}]


def hand(df, params):
    import math
    p = int(params.get("period", 20))
    names = []
    for c in list(df.columns):
        if isinstance(c, str) and c.startswith("other_close_") and c[len("other_close_"):].isdigit():
            names.append(c)
    moves = []
    for c in names:
        vals = list(df[c])
        t = len(vals) - 1
        try:
            a = float(vals[t])
            b = float(vals[t - p])
        except (TypeError, ValueError):
            continue
        if a != a or b != b:
            continue
        if math.isinf(a) or math.isinf(b):
            continue
        if not (a > 0 and b > 0):
            continue
        moves.append(math.log(a / b))
    n = len(moves)
    if n == 0:
        return float("nan")
    k = (n + 2) // 3
    ordered = sorted(moves)
    ordered.reverse()
    total = 0.0
    for i in range(k):
        total = total + ordered[i]
    return total / k
