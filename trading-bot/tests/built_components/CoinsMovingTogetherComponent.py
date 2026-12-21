"""Spec of CoinsMovingTogetherComponent for the standard checks (component_harness.py), written by the components step: its settings (the defaults first) and a hand computation that uses only the rows up to bar t."""
CLASS = 'CoinsMovingTogetherComponent'
SETTINGS = [{}, {"period": 5}, {"period": 60}, {"period": 20, "horizon": "period", "form": "share"}]


def hand(df, params):
    n = int(params.get("period", 20))
    horizon = params.get("horizon", "bar")
    form = params.get("form", "net")
    names = ["close"]
    ks = []
    for c in list(df.columns):
        if isinstance(c, str) and c.startswith("other_close_") and c[12:].isdigit():
            ks.append(int(c[12:]))
    for k in sorted(ks):
        names.append("other_close_" + str(k))
    series = [[float(x) for x in list(df[c])] for c in names]
    t = len(series[0]) - 1

    def present(x):
        return x == x and x not in (float("inf"), float("-inf"))

    def reading(i, j):
        counted = 0
        up = 0
        down = 0
        for s in series:
            a = s[i]
            b = s[j]
            if present(a) and present(b):
                counted += 1
                if a > b:
                    up += 1
                elif a < b:
                    down += 1
        if counted == 0:
            return float("nan")
        if form == "share":
            return up / counted
        return (up - down) / counted

    if horizon == "period":
        return reading(t, t - n)
    total = 0.0
    for r in range(t - n + 1, t + 1):
        x = reading(r, r - 1)
        if x != x:
            return float("nan")
        total += x
    return total / n
