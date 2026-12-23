"""Which cost set is true: what the live bot really paid a trade, against the backtest engine's costs and those measured on Kraken's order book (asked by test 3, path_to_live.py).

  VENV_PYTHON orchestration/path_to_live/helper/fills_cost.py FILLS.csv --fee 0.0005     (columns: hour, coin, order, filled, price, close)

The rule, written 2026-12-23 before any fill was read: a fill's cost = (its price - the close of the hour decided on) ÷ that close, signed so that paying more is
positive, plus the fee; averaged over all fills, weighted by the money traded; the same average with each set, on the same fills. The closer set is used, provided the real
average is at least 2 standard errors from the other one (whole hours drawn again, 10,000 times). Else the fills cannot tell: no answer.
Why this cannot leak: it reads past fills and chooses a cost, never a strategy; no backtest is read.
"""
import argparse, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
DRAWS, APART = 10_000, 2.0


def cost_of_fills(f, fee):
    """Each fill's money and its real cost, a share of the price."""
    f = f[(f.filled.astype(float).abs() > 0) & f.price.notna() & f.close.notna()].copy()
    f["money"] = f.filled.astype(float).abs() * f.price.astype(float)
    f["real"] = np.sign(f.order.astype(float)) * (f.price.astype(float) / f.close.astype(float) - 1) + fee
    return f


def compare(f, engine, measured, seed=0):
    """The averages weighted by the money, the real one's standard error, and the set the rule names (None: the fills cannot tell)."""
    w, ids = f.money.to_numpy(), pd.factorize(f.hour)[0]
    mean = lambda x: float((x * w).sum() / w.sum())
    sets = {"engine": mean(f.coin.map(engine).to_numpy()), "measured": mean(f.coin.map(measured).to_numpy())}
    top, money = np.bincount(ids, f.real * w), np.bincount(ids, w)
    k = np.random.default_rng(seed).integers(0, len(money), (DRAWS, len(money)))
    real, err = mean(f.real.to_numpy()), float((top[k].sum(1) / money[k].sum(1)).std())
    near, far = sorted(sets, key=lambda s: abs(sets[s] - real))
    return {"fills": len(f), "hours": len(money), "money": float(w.sum()), "real": real, "error": err, **sets, "errors_from_the_other": abs(real - sets[far]) / err,
            "costs": near if abs(real - sets[far]) >= APART * err else None}


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("fills", type=Path); a.add_argument("--fee", type=float, required=True)
    x = a.parse_args()
    sys.path[:0] = [str(STEPS.parents[1] / "live_preparation/coin_choice/helper")]
    import backtest as bt
    import coin_choice
    venue = coin_choice.venue_table(STEPS / "runs/coin_choice_replay")
    f = cost_of_fills(pd.read_csv(x.fills), x.fee)
    coins = {c: c[:-3] for c in f.coin.unique()}
    print(json.dumps(compare(f, {k: bt.engine_cost(c) for k, c in coins.items()}, {k: venue[c]["fee"] + .5 * venue[c]["spread"] + venue[c]["slip25"] for k, c in coins.items()}), indent=1))


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common"))
    import pinned  # noqa: E402
    pinned.ensure()
    main()
