"""F8, the operator's design (2026-12-07, "Go", with a switch back to the previous logic): (1) each coin's combined
return scaled to a daily volatility target (coin scalar = target / the coin's measured daily volatility), (2) one
correlation factor so the portfolio reaches the same target. Measured on v8's common records against the previous logic
(one size for everything) at the same portfolio volatility. Writes coin_scaling.json here.

In-sample: the scalars are measured on the same history they are judged on (a coin's volatility only, never a result's
sign); live would use them fixed, from this history.

  VENV_PYTHON coin_scaling.py [DAILY_TARGET]
"""
import json, math, sys
from pathlib import Path
import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import combine as cb
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 0.20 / math.sqrt(365)        # 20 % a year: a 40 % planning fall
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
ret, _ = cb.per_coin({b["key"]: b["weight"] for b in v8["books"]}, rows, "common")


def measures(day):
    eq = (1 + day).cumprod()
    return {"sharpe": round(day.mean() / day.std() * math.sqrt(365), 3), "annual_vol": round(day.std() * math.sqrt(365), 4),
            "yearly_mean": round(day.mean() * 365, 4), "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


coin_vol = ret.groupby(level="coin").std()
scalar = TARGET / coin_vol                                              # step 1: each coin at the target
scaled = ret * scalar.reindex(ret.index.get_level_values("coin")).to_numpy()
before = scaled.groupby(level="day").mean()
factor = TARGET / before.std()                                         # step 2: the correlation factor
new = before * factor
old_day = ret.groupby(level="day").mean()
size = TARGET / old_day.std()                                          # the previous logic at the same volatility
out = {"daily_target": round(TARGET, 5), "coin_daily_vol": {c: round(v, 5) for c, v in coin_vol.items()},
       "coin_scalar": {c: round(v, 3) for c, v in scalar.items()}, "correlation_factor": round(factor, 3),
       "new_logic": measures(new), "previous_logic_same_vol": {"size": round(size, 3), **measures(old_day * size)},
       "coins_by_scalar": [round(scalar.min(), 2), round(scalar.median(), 2), round(scalar.max(), 2)]}
(Path(__file__).resolve().parent / "coin_scaling.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: v for k, v in out.items() if k not in ("coin_daily_vol", "coin_scalar")}, indent=1))
