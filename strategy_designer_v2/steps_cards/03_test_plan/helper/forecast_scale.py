"""The measured forecast scale (step 3's card, "The forecast's scale"; common/forecast.md, point 3; F9, 2026-12-07).

A strategy's forecast is meant to average 10, in absolute value, on the bars it speaks (its regime has a strategy and
its forecast is not 0), so that a position at forecast 10 carries the risk the sizing aims at. `standardise` with
target 10 gives that only for a component that speaks on every bar; for one that is 0 on most bars, or read only in a
regime that picks its extremes, it does not (runs/F9_FORECAST_SCALE_RUN.md). So step 3's code measures it:

1. every standardise of the config's strategies is set to target 10 (the plan's guess, if any, dropped), its cap
   raised out of reach, so the measure sees each forecast's size before any cap;
2. the strategy's forecast is computed by the bot's own AdvancedStrategy, bar by bar, on the plan's coins and bar size
   over the plan's folds (the research data step 4 will test on): its warm-up first, then every bar of the windows;
3. k is the number for which the average of min(20, k x |forecast|) over the bars it speaks is 10 (20: the engine's
   cap on the forecast);
4. each component's target becomes 10 x k ** (1 / p), p the product of the exponents of the `signed_power` steps
   after its standardise (1 without one): its value grows as its target to the power p, so every component, and the
   forecast (their weighted mean), is multiplied by k. The plan's own `cap` is kept.

What it reads: the coins' closes and other bar columns, through the strategy's own components, over the plan's folds
(never a later bar, never the unseen dates or the sealed holdout: only the fold windows and the warm-up before the
first). What it never reads: a return after a bar, a position, a result. Why this cannot leak: each bar's forecast is
the strategy's own, computed from bars up to that bar's close; k is one number fixed before step 4 runs, and it sets
how large the positions are, never their side or their timing.

  VENV_PYTHON forecast_scale.py CONFIG_JSON --coins "BTC, ETH" --bar 1d --period "folds A, B, C, D"   (prints the result)
"""
import argparse, copy, datetime, json, re, sys, tempfile
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
BOT = REPO / "trading-bot"
DATA = BOT / "local_data"
FOLDS = BOT / "config" / "folds.yaml"
AIM, CAP, OUT_OF_REACH = 10.0, 20.0, 1e12


def strategy_components(config):
    for reg in (config.get("strategies", {}).get("regimes") or {}).values():
        for c in (reg or {}).get("components", []):
            yield c


def power(c):
    """The product of the exponents of the signed_power steps after the component's standardise (1 without one)."""
    e = 1.0
    for t in c.get("transforms", [])[1:]:
        if t.get("op") == "signed_power":
            e *= float(t["params"]["exponent"])
    return e


def measuring_config(config):
    """The config the measure runs: every strategies standardise at target 10, its cap out of reach."""
    m = copy.deepcopy(config)
    for c in strategy_components(m):
        t = c["transforms"][0]
        if t.get("op") != "standardise":
            raise ValueError(f"component {c.get('id')}: its first transform is not standardise")
        t["params"].pop("target", None)
        t["params"]["cap"] = OUT_OF_REACH
    return m


def with_targets(config, k):
    """The plan's config with each strategies standardise at target 10 x k ** (1 / power); its own cap kept."""
    out = copy.deepcopy(config)
    for c in strategy_components(out):
        c["transforms"][0]["params"]["target"] = round(AIM * k ** (1.0 / power(c)), 4)
    return out


def solve(a):
    """k with mean(min(CAP, k a)) = AIM (bisection: the mean rises with k); None without a bar that speaks."""
    a = np.asarray(a, float)
    if not len(a) or not a.max() > 0:
        return None
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        k = (lo * hi) ** 0.5
        lo, hi = (k, hi) if np.minimum(CAP, k * a).mean() < AIM else (lo, k)
    return (lo * hi) ** 0.5


def fold_windows(period):
    """[(start, end)] of the plan's folds ('folds A, B, C, D'); dates are used, never printed or written."""
    m = re.fullmatch(r"folds? ([A-Z](?:, [A-Z])*)", period.strip())
    if not m:
        raise ValueError(f"the period is not a list of folds: {period!r}")
    folds = yaml.safe_load(FOLDS.read_text())["folds"]
    return [(pd.Timestamp(str(w["start"])), pd.Timestamp(str(w["end"])) + pd.Timedelta(days=1))
            for f in m.group(1).split(", ") for w in folds[f]]


def speaking_sizes(config, coin, bar, windows):
    """|forecast| before the cap, on every bar of the windows where the strategy speaks, for one coin."""
    if str(BOT) not in sys.path:
        sys.path.insert(0, str(BOT))
    from strategies.main_strategy import AdvancedStrategy
    path = DATA / f"kraken_{coin}USD_{bar}.csv"
    if not path.exists():
        return [], f"{coin}: no {bar} data file"
    d = pd.read_csv(path, usecols=["timestamp", "open", "high", "low", "close", "volume"])
    d["timestamp"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
    d = d.drop_duplicates("timestamp").sort_values("timestamp").reset_index(drop=True)
    first, last = min(s for s, _ in windows), max(e for _, e in windows)
    d = d[d.timestamp < last].reset_index(drop=True)              # nothing after the plan's last window
    inside = np.zeros(len(d), bool)
    for s, e in windows:
        inside |= ((d.timestamp >= s) & (d.timestamp < e)).to_numpy()
    if not inside.any():
        return [], f"{coin}: no bar in the plan's windows"
    with tempfile.TemporaryDirectory() as tmp:
        cfg = Path(tmp) / "config.json"
        cfg.write_text(json.dumps(config))
        s = AdvancedStrategy(config_path=str(cfg))
        start = max(0, int(np.argmax(inside)) - int(getattr(s, "required_bars", 0)) - 1)
        sizes = []
        for i in range(start, len(d)):
            s.update(d.iloc[i:i + 1])
            if not inside[i] or not s.is_ready():
                continue
            _, _, _, _, dbg = s.generate_forecast()
            comps = dbg.get("components") or {}
            if not comps or "not_ready_component" in comps:
                continue
            u = sum(v["weighted_contribution"] for v in comps.values() if isinstance(v, dict))
            if np.isfinite(u) and abs(u) > 1e-12:
                sizes.append(abs(u))
    return sizes, None


def measure(config, coins, bar, period):
    """The measured scale: {k, the speaking bars counted, per coin, the targets set, what was not measured}, and the
    config with its targets. With no bar that speaks, k is None and the config is returned unchanged (targets 10)."""
    windows = fold_windows(period)
    mcfg = measuring_config(config)
    sizes, per_coin, notes = [], {}, []
    for coin in [c.strip() for c in coins.split(",") if c.strip()]:
        a, why = speaking_sizes(mcfg, coin, bar, windows)
        per_coin[coin] = len(a)
        sizes += a
        if why:
            notes.append(why)
    k = solve(sizes)
    a = np.asarray(sizes, float)
    result = {"rule": "every strategies standardise at target 10 x k ** (1 / p); k: the average of min(20, k |forecast|) "
                      "on the bars the strategy speaks is 10 (step 3's card, the forecast's scale)",
              "coins": coins, "bar": bar, "period": period, "speaking_bars": int(len(a)), "per_coin": per_coin,
              "k": None if k is None else round(k, 6),
              "mean_abs_at_target_10": round(float(np.minimum(CAP, a).mean()), 3) if len(a) else None,
              "share_at_cap_at_target_10": round(float((a >= CAP).mean()), 4) if len(a) else None,
              "share_at_cap_measured": round(float((k * a >= CAP).mean()), 4) if k else None,
              "not_measured": notes}
    if k is None:
        result["targets"] = None
        return result, measuring_config_targets_10(config)
    out = with_targets(config, k)
    result["targets"] = {c["id"]: c["transforms"][0]["params"]["target"] for c in strategy_components(out)}
    result["powers"] = {c["id"]: power(c) for c in strategy_components(out)}
    return result, out


def measuring_config_targets_10(config):
    """The plan's config with every strategies standardise at target 10 (no speaking bar: nothing to measure)."""
    out = copy.deepcopy(config)
    for c in strategy_components(out):
        c["transforms"][0]["params"].pop("target", None)
    return out


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("config", type=Path)
    a.add_argument("--coins", required=True)
    a.add_argument("--bar", required=True)
    a.add_argument("--period", required=True)
    x = a.parse_args()
    res, _ = measure(json.loads(x.config.read_text()), x.coins, x.bar, x.period)
    print(json.dumps(res, indent=1))
