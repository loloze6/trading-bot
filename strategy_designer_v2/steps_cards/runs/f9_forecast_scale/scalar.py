"""F9, part 2, the measured forecast scalar (the designer's decision, 2026-12-07): one rule for every strategy, its
targets set by code, never by the model. The strategy's forecast on the bars it speaks (the bars of its own research
record where its forecast is not 0, i.e. its regime is on and the value is not 0) is multiplied by one number k, chosen
so that its average absolute value, capped at 20 as the engine caps it, is 10:
    mean over speaking bars of min(20, k x |forecast|) = 10
(k scales the forecast itself, as a forecast scalar does.)
A forecast recorded at the cap is read as 20 (its size before the cap is not recorded): for k < 1 that under-reads it,
so the new average can end a little above 10. Every standardise of the strategy's config gets target = its target
(10 when not written) x k ** (1 / e), e the exponent of the component's signed_power steps (1 without one): the forecast
is the weighted mean of its components, so scaling every one by k scales it by k (up to the caps). (First version,
2026-12-07: x k for every component, wrong for the 3 strategies with a signed_power: 030-03, 018-05, 011-01.b2.)

  VENV_PYTHON scalar.py        writes scalar.json here: per v8 book, k and the new target of each standardise

Why this cannot leak in the research: it reads the sizes of the strategy's own forecasts on its research record,
never a return; it changes how large a position is, never its side or its timing. In the unseen test and the live bot
it is a fixed number, set before.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(HERE))
from measure import BOOKS, record  # noqa: E402

CAP, AIM = 20.0, 10.0


def solve(a):
    """k with mean(min(CAP, k a)) = AIM, a = |forecast| on speaking bars (bisection: the mean rises with k)."""
    lo, hi = 1e-3, 1e3
    for _ in range(200):
        k = (lo * hi) ** 0.5
        lo, hi = (k, hi) if np.minimum(CAP, k * a).mean() < AIM else (lo, k)
    return (lo * hi) ** 0.5


def power(c):
    """The product of the exponents of the signed_power ops after standardise (1 without one): the component's value
    grows as (its standardised value) ** power."""
    e = 1.0
    for t in c["transforms"][1:]:
        if t["op"] == "signed_power":
            e *= t["params"]["exponent"]
    return e


def targets(cfg, k):
    """Each component's target, so that the forecast is k times today's (below the caps): k ** (1 / power) times its
    target, since a value standardised to a target t is proportional to t and a power e raises it to t ** e."""
    out = {}
    for r in cfg["strategies"]["regimes"].values():
        for c in (r or {}).get("components", []):
            t = c["transforms"][0]
            assert t["op"] == "standardise"
            out[c["id"]] = round(t["params"].get("target", 10.0) * k ** (1.0 / power(c)), 4)
    return out


if __name__ == "__main__":
    out = {}
    for key in BOOKS:
        run, rid = key.split("__", 1)
        a = pd.read_csv(record(key) / "chart_bars.csv.gz", usecols=["forecast"]).forecast.abs()
        a = a[a > 1e-9].to_numpy()
        k = solve(a)
        res = json.loads((STEPS / "orchestration/common_record" / run / f"{rid}.json").read_text())
        cfg = json.loads((STEPS / res["plan"]).with_name(rid + "_config.json").read_text())
        out[rid] = {"speaking_bars": int(len(a)), "mean_abs_now": round(float(a.mean()), 2),
                    "share_at_cap_now": round(float((a >= CAP - 0.005).mean()), 3), "k": round(k, 4),
                    "targets_now": targets(cfg, 1.0),
                    "targets_new": targets(cfg, k),
                    "mean_abs_expected": round(float(np.minimum(CAP, k * a).mean()), 2),
                    "share_at_cap_expected": round(float((np.minimum(CAP, k * a) >= CAP - 0.005).mean()), 3)}
        print(rid[:40].ljust(40), out[rid]["mean_abs_now"], "k", out[rid]["k"], out[rid]["targets_new"])
    (HERE / "scalar.json").write_text(json.dumps(out, indent=1) + "\n")
