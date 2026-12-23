"""Lead 5: what one year can look like, and how much a few months of live results tell before money is added.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/adding_money.py [spot]
Days: the replay without hindsight from 2022 on the traded prices, paid costs (traded.py), at its size for a 20 % worst fall (`spot`: a check only).
20,000 years of 365 days, drawn in blocks of 20 days in a row. Three worlds: the edge as measured, half of it, none (the mean cut, the swings kept).
Tests of a step: after 1, 3, 6, 9, 12 months, the result is at or above the 20 % line of the world "as measured" (so a true edge passes 4 times in 5), and
the fall so far under 20 %. Good test: a world without edge passes seldom. No condition is tuned here: one line, five dates.
Why this can't leak: past days only; it chooses no strategy."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cp, traded
def worlds(d, n=20000, days=365, block=20):
    rng = np.random.default_rng(20261223); a = d.to_numpy(); i = rng.integers(0, len(a) - block, (n, days // block + 1))
    ix = (i[:, :, None] + np.arange(block)).reshape(n, -1)[:, :days]; x = a[ix]
    return {"as measured": x, "half the edge": x - a.mean() / 2, "no edge": x - a.mean()}
def falls(x): e = np.cumprod(1 + x, axis=1); return 1 - e / np.maximum(np.maximum.accumulate(e, axis=1), 1), e
if __name__ == "__main__":
    P = traded.parts(); d = traded.priced(P["spot" if "spot" in sys.argv else "joined"]); d = d * cp.at20(lambda s: d * s); X = worlds(d); out = {"yearly on the days": cp.show(d)["yearly"]}; line = {}
    for w, x in X.items():
        f, e = falls(x); y = e[:, -1] - 1; m = np.maximum.accumulate(f, axis=1); r = {"year, % (1 in 10 below, middle, 1 in 10 above)": [round(100 * float(np.quantile(y, q))) for q in (.1, .5, .9)], "years lost %": round(100 * float((y < 0).mean())), "fall over 20 % in the year %": round(100 * float((m[:, -1] > .2).mean())), "over 30 %": round(100 * float((m[:, -1] > .3).mean()))}
        for k, t in ((1, 30), (3, 91), (6, 182), (9, 273), (12, 365)):
            v = e[:, t - 1] - 1; line.setdefault(k, float(np.quantile(v, .2))); r[f"passes at {k} months %"] = round(100 * float(((v >= line[k]) & (m[:, t - 1] < .2)).mean()))
        out[w] = r
    out["the line, % won since the start"] = {k: round(100 * v, 1) for k, v in line.items()}; print(json.dumps(out, indent=1))
    if "spot" not in sys.argv: (HERE / "adding_money.json").write_text(json.dumps(out, indent=1) + "\n")
