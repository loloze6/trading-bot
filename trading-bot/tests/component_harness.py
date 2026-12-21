"""The standard checks of a strategy component (strategy_designer_v2 components step, 2026-11-17).

The same checks for every component, written once; the model that writes a component never writes the test that
judges it. Each check returns a list of failures (empty when it passes).

  check_warmup     not ready before get_required_periods() rows, ready at it
  check_hand       the class matches an independent hand computation that uses only the rows up to bar t
  check_engine     the engine runs it as a forecast source, with standardise first as step 3 writes every config;
                   the config validator accepts it in a strategy and in a regime rule
  check_real_data  on every cached coin's daily bars, a finite value on every bar once warm where every input it
                   reads has a value (a bar with an input missing may have none: counted, topic 77)
  check_defaults   (a class given a new setting) its output at the old defaults is unchanged on real data
  check_new_setting (a class given a new setting) its output at the wish's settings differs on real data from the
                   output without the new setting: a setting that changes nothing is not added
  check_catalogue  every class in strategy_components.py has one row in step 3's component catalogue

No lookahead by construction: the engine hands a component the rows up to bar t only, so a component cannot read a
later bar; check_hand checks it reads the right ones.

CLI (the components step calls it with the venv's python):
  python component_harness.py SPEC.py [--real-data] [--old-source FILE] [--catalogue FILE]
SPEC.py holds CLASS (the class name), SETTINGS (a list of params dicts, the first being the defaults) and
hand(df, params) -> float. Exit 0 when every check passes; one line per failure otherwise.
"""
import argparse, importlib.util, math, re, sys
from pathlib import Path

import numpy as np
import pandas as pd

TBOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TBOT))

from strategies.strategy_base import MarketRegime, ZERO_ACTIVITY  # noqa: E402
from strategies.strategy_engine import ConfigDrivenStrategyEngine  # noqa: E402
from tools.validate_config import validate  # noqa: E402
import strategies.strategy_components as SC  # noqa: E402

PREFIX = "strategies.strategy_components."
DATA = TBOT / "local_data"
COMPONENTS_FILE = TBOT / "strategies" / "strategy_components.py"


def synthetic_bars(n=400, seed=7):
    """Daily OHLCV bars, a random walk with positive volume and a consistent high-low range."""
    rng = np.random.default_rng(seed)
    close = 100.0 * np.exp(np.cumsum(rng.normal(0.0, 0.02, n)))
    open_ = np.r_[close[0], close[:-1]] * np.exp(rng.normal(0.0, 0.005, n))
    high = np.maximum(open_, close) * np.exp(np.abs(rng.normal(0.0, 0.01, n)))
    low = np.minimum(open_, close) * np.exp(-np.abs(rng.normal(0.0, 0.01, n)))
    return pd.DataFrame({"timestamp": pd.date_range("2021-03-01", periods=n, freq="D"), "open": open_, "high": high,
                         "low": low, "close": close, "volume": rng.lognormal(10.0, 0.5, n)})


#: Synthetic values of each feed a component may declare (consumes_feeds), drawn like the real ones look. A feed not
#: here cannot be checked on synthetic bars: the check says so.
SYNTHETIC_FEEDS = {
    "funding_rate": lambda rng, n: rng.normal(0.0001, 0.0003, n),
    "fear_greed": lambda rng, n: rng.integers(5, 95, n).astype(float),
    "taker_total_volume": lambda rng, n: rng.lognormal(10.0, 0.5, n),
    "taker_buy_volume": lambda rng, n: rng.lognormal(10.0, 0.5, n) * 0.5,
    "dvol": lambda rng, n: rng.uniform(30.0, 120.0, n),
    "perp_buy_volume": lambda rng, n: rng.lognormal(8.0, 0.5, n),
    "perp_sell_volume": lambda rng, n: rng.lognormal(8.0, 0.5, n),
    "liquidation_volume": lambda rng, n: rng.lognormal(3.0, 1.0, n),
    "open_interest": lambda rng, n: 3000.0 * np.exp(np.cumsum(rng.normal(0.0, 0.03, n))),
    "sp500": lambda rng, n: 4000.0 * np.exp(np.cumsum(rng.normal(0.0003, 0.01, n))),
    "vix": lambda rng, n: 12.0 + rng.gamma(2.0, 4.0, n),
    "bitfinex_usd_lending": lambda rng, n: rng.uniform(0.0001, 0.001, n),
    "us_10y_yield": lambda rng, n: 3.0 + np.cumsum(rng.normal(0.0, 0.05, n)),
    "us_2y_yield": lambda rng, n: 2.5 + np.cumsum(rng.normal(0.0, 0.05, n)),
    "wiki_views": lambda rng, n: rng.integers(100, 20000, n).astype(float),
    "trade_count": lambda rng, n: rng.integers(50, 5000, n).astype(float),
}


def _synthetic_other_coins(rng, n, coins=11):
    """A feed family (data/feed_registry.py, FEED_FAMILIES): the run's other coins, each a random walk of candles like
    synthetic_bars', in the columns the engine gives (data/other_coins.columns); a few empty bars, as holes."""
    from data.other_coins import FIELDS, column
    out = {}
    for k in range(1, coins + 1):
        close = 100.0 * np.exp(np.cumsum(rng.normal(0.0, 0.02, n)))
        open_ = np.r_[close[0], close[:-1]]
        bars = {"open": open_, "high": np.maximum(open_, close) * 1.005, "low": np.minimum(open_, close) * 0.995,
                "close": close, "volume": rng.lognormal(10.0, 0.5, n)}
        hole = rng.random(n) < 0.02
        for f in FIELDS:
            out[column(f, k)] = np.where(hole, np.nan, bars[f])
    return out


#: Synthetic columns of each feed family a component may declare.
SYNTHETIC_FAMILIES = {"other_coins": _synthetic_other_coins}


def with_feeds(cls, df, seed=11):
    """The bars plus a synthetic column for each feed the class declares and the bars lack (2026-12-17: a component
    that reads a feed is checked like any other)."""
    missing = [f for f in getattr(cls, "consumes_feeds", ()) if f not in df.columns]
    if not missing:
        return df
    rng = np.random.default_rng(seed)
    unknown = [f for f in missing if f not in SYNTHETIC_FEEDS and f not in SYNTHETIC_FAMILIES]
    if unknown:
        raise ValueError(f"no synthetic values for feed(s) {unknown}: add them to SYNTHETIC_FEEDS")
    cols = {}
    for f in missing:
        if f in SYNTHETIC_FAMILIES:
            cols.update(SYNTHETIC_FAMILIES[f](rng, len(df)))
        else:
            cols[f] = SYNTHETIC_FEEDS[f](rng, len(df))
    return pd.concat([df, pd.DataFrame(cols, index=df.index)], axis=1)


def bars_for(cls, params, df=None):
    """The data a check uses: the given data, else synthetic bars long enough for the component's warm-up (and for
    the engine's standardise window after it), with the feeds the class reads."""
    if df is not None:
        return df
    req = cls(parameters=dict(params)).get_required_periods()
    return with_feeds(cls, synthetic_bars(max(400, 2 * req + 100)))


def value(cls, params, df):
    c = cls(parameters=dict(params))
    c.update(df)
    return float(c.raw_value()), c


def same(a, b):
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)


def distinct_settings(cls, settings):
    """The settings that differ in what the component is built with: a setting that spells out the defaults is the same
    component as {} (RiseTimesVolatilityCalmnessComponent's spec listed both: its slowest check ran twice)."""
    skip = {"data", "debug_info", "_raw_value", "confidence", "name", "weight", "parameters"}
    out, seen = [], set()
    for p in settings:
        inst = cls(parameters=dict(p))
        key = tuple(sorted((k, v) for k, v in vars(inst).items()                      # the settings it holds
                           if k not in skip and isinstance(v, (int, float, str, bool, type(None)))))
        if key not in seen:
            seen.add(key); out.append(p)
    return out


def check_warmup(cls, params, df=None):
    df = bars_for(cls, params, df)
    req = cls(parameters=dict(params)).get_required_periods()
    out = []
    if req > 1 and value(cls, params, df.iloc[:req - 1])[1].is_ready():
        out.append(f"warm-up {params}: ready with {req - 1} rows, before get_required_periods() = {req}")
    if not value(cls, params, df.iloc[:req])[1].is_ready():
        out.append(f"warm-up {params}: not ready with {req} rows = get_required_periods()")
    return out


def check_hand(cls, settings, hand, df=None):
    out = []
    given = df
    for params in settings:
        df = bars_for(cls, params, given)
        req = cls(parameters=dict(params)).get_required_periods()
        for t in sorted({req - 1, req + 36, len(df) - 1}):
            if t < 0 or t >= len(df):
                continue
            rows = df.iloc[: t + 1]
            got, _ = value(cls, params, rows)
            want = float(hand(rows.copy(), dict(params)))
            if not same(got, want):
                out.append(f"hand computation {params} at bar {t}: class {got!r}, hand {want!r}")
    return out


STANDARDISE = {"op": "standardise", "params": {"window": 60, "min_periods": 20}}   # step 3's rule: standardise first


def _strategy(cls_name, params):
    return {"warmup": 5, "regimes": {
        "unknown": {"components": [{"id": "c", "class": PREFIX + cls_name, "params": params, "weight": 1.0,
                                    "transforms": [STANDARDISE, {"op": "clip", "params": {"min": -20, "max": 20}}]}]},
        "trending": None, "mean_reversion": None, "chop": None}}


def check_engine(cls, params, df=None):
    df = bars_for(cls, params, df)
    name, out = cls.__name__, []
    req = cls(parameters=dict(params)).get_required_periods()
    eng = ConfigDrivenStrategyEngine(_strategy(name, params))
    start = req + STANDARDISE["params"]["window"] + 5
    for i in range(2, len(df) + 1):
        eng.update(df.iloc[:i])
        if i >= start:
            fc, dbg = eng.forecast(MarketRegime.UNKNOWN)
            if "not_ready_component" in dbg or not np.isfinite(fc):
                out.append(f"engine {params}: no finite forecast at row {i} ({dbg})")
                break
    flat = {"mode": "threshold_rules", "components": [], "rules": [], "default_regime": "unknown"}
    errs = validate({"regime_detector": flat, "strategies": {**_strategy(name, params), "warmup": 2 * req + 5}})
    if errs:
        out.append(f"validator, as a forecast source: {errs}")
    detector = {"mode": "threshold_rules", "components": [{"id": "x", "class": PREFIX + name, "params": params}],
                "rules": [{"regime": "trending", "any_of": [[{"id": "x", "op": "gt", "value": 0.0}]]}],
                "default_regime": "unknown"}
    errs = validate({"regime_detector": detector, "strategies": {**_strategy("PriceEvolutionComponent", {"period": 5}),
                                                                 "warmup": 2 * req + 5}})
    if errs:
        out.append(f"validator, in a regime rule: {errs}")
    return out


def real_data(bar="1d", feeds=(), coins=None):
    """Every cached Kraken coin's bars, by coin (or only `coins`, e.g. ['BTCUSD']). With `feeds`, the run's other
    coins (the family 'other_coins') are added as the engine adds them (data/other_coins.py), the list being the coins
    read here, from the bar after which another coin always has a close (before it such a component has nothing to
    read at some bars); another feed is not computable here and raises."""
    files = [f for f in sorted(DATA.glob(f"kraken_*_{bar}.csv"))
             if coins is None or f.stem.split("_")[1] in coins]
    listed = [f.stem.split("_")[1] for f in files]
    out = {}
    for f in files:
        coin = f.stem.split("_")[1]
        d = pd.read_csv(f)
        d["timestamp"] = pd.to_datetime(d["timestamp"])
        d = d.reset_index(drop=True)
        if feeds:
            seconds = {"1h": 3600, "4h": 14400, "1d": 86400}[bar]
            lo, hi = str(d["timestamp"].min().date()), str(d["timestamp"].max().date())
            if "other_coins" in feeds:
                from data.other_coins import other_coins_frame
                m = other_coins_frame(coin, listed, lo, hi, seconds, "kraken")
                d = d.merge(m, on="timestamp", how="left")
                has = d[[c for c in m.columns if c.startswith("other_close_")]].notna().any(axis=1)
                # from the bar after which another coin always has a close (before it the run has no market at some
                # bars: a component reading it has nothing to read there, an honest NaN, not a defect)
                d = d[has[::-1].cummin()[::-1]].reset_index(drop=True) if has.iloc[-1] else d.iloc[:0]
            files = [x for x in feeds if x != "other_coins"]
            for x in files:   # a feed stored in a file (2026-12-17)
                d = d.merge(feed_on_bars(x, coin, seconds, lo, hi), on="timestamp", how="left")
                if FEED_FILL_OF(x) == "carry_forward":
                    d[x] = d[x].ffill()
            if files:
                has = d[files].notna().all(axis=1)
                d = d[has.cummax()].reset_index(drop=True) if has.any() else d.iloc[:0]
        out[coin] = d
    return out


def FEED_FILL_OF(name):
    from data.feed_registry import FEED_FILL
    return FEED_FILL[name]


def feed_on_bars(name, coin, seconds, start="2020-01-01", end="2020-01-02"):
    """A feed stored in a file, as a bar of `seconds` reads it on the Kraken venue: the file the engine's own fetcher
    names for the coin (data/feed_registry.py: the funding of Kraken from krakenfutures_<COIN>_funding_1h.csv), its rows
    shifted by the feed's delay (FEED_DELAY_SECONDS), bucketed on the bar grid (the bar [T, T + bar) takes the rows
    stamped inside it) and combined by the feed's FEED_AGG,
    as DataManager._premerge_aux_feeds does; the fill is applied by the caller. A feed whose window is longer than the
    bar is refused, as the engine's causality guard refuses it. A feed on the run's bar (BAR, other than the market's)
    is computed by its own fetcher at the bar over [start, end]. Empty when the coin has no file."""
    from data.feed_registry import FEED_AGG, FEED_DELAY_SECONDS, FEED_REGISTRY, FEED_WINDOW_SECONDS
    window = FEED_WINDOW_SECONDS[name]
    if not isinstance(window, str) and window > seconds:
        raise ValueError(f"real data: feed {name} covers {window} s, longer than a bar of {seconds} s: the engine "
                         f"refuses it on this bar")
    if isinstance(window, str):    # a feed on the run's bar (BAR): its fetcher computes it at the bar, over the span
        x = FEED_REGISTRY[name]([coin], start, end, data_dir=str(DATA), exchange="kraken",
                                bar_seconds=seconds).get_data(coin)
        return x[["timestamp", name]] if len(x) else pd.DataFrame(columns=["timestamp", name])
    fetcher = FEED_REGISTRY[name]([coin], "2020-01-01", "2020-01-02", data_dir=str(DATA), exchange="kraken")
    f = Path(fetcher._csv_path(coin))
    if not f.exists():
        return pd.DataFrame(columns=["timestamp", name])
    x = pd.read_csv(f, usecols=["timestamp", name])
    shift = pd.Timedelta(seconds=float(FEED_DELAY_SECONDS[name]))   # usable only from its stamp + the feed's delay
    if FEED_AGG[name] == "accrue":   # a rate summed over the bar, as the engine does (DataManager.accrue_on_grid)
        from data.data_manager import accrue_on_grid
        x["timestamp"] = pd.to_datetime(x["timestamp"]) + shift
        return accrue_on_grid(x, name, float(fetcher.interval_seconds), seconds)
    x["timestamp"] = (pd.to_datetime(x["timestamp"]) + shift).dt.floor(f"{seconds}s")
    return x.groupby("timestamp", as_index=False)[name].agg(FEED_AGG[name])


def values_on(cls, params, d, reasons=None):
    """The component's value on every bar of d once warm (each computed from the rows up to that bar). `reasons`: a
    list filled with the component's own reason on each of those bars (debug_info["reason"], None without one)."""
    c = cls(parameters=dict(params))
    req = c.get_required_periods()
    vals = []
    for t in range(max(req, 1) - 1, len(d)):
        c.update(d.iloc[: t + 1])
        vals.append(float(c.raw_value()) if c.is_ready() else float("nan"))
        if reasons is not None:
            reasons.append((getattr(c, "debug_info", None) or {}).get("reason"))
    return np.array(vals)


def real_data_bars(cls, params, data=None):
    """{coin: (bars once warm, bars with an input missing, bars undefined for zero activity, bars without a value
    otherwise)}.

    An input missing (2026-12-21, topic 77's rule): a feed stored in a file that the component reads (its
    consumes_feeds, the other coins' family apart: real_data starts it where another coin always has a close) is empty
    on one of the rows the component reads at the bar, the last get_required_periods() rows. Since topic 77 a measure
    whose input is missing gives no value, so such a bar may have none; it is counted, never a failure. Every other bar
    once warm must have a finite value, except (topic 81, the operator 2026-12-21) a bar where the component says its
    measure is undefined because the activity it is measured against was zero (debug_info["reason"] ZERO_ACTIVITY: a
    share of a day when nothing traded); also counted, never a failure."""
    feeds = [f for f in getattr(cls, "consumes_feeds", ()) if f != "other_coins"]
    data = real_data(feeds=getattr(cls, "consumes_feeds", ())) if data is None else data
    req = max(cls(parameters=dict(params)).get_required_periods(), 1)
    out = {}
    for coin, d in data.items():
        why = []
        v = values_on(cls, params, d, reasons=why)
        cols = [f for f in feeds if f in d.columns]
        if cols:
            gap = d[cols].isna().any(axis=1).astype(int).rolling(req, min_periods=1).max().to_numpy()[req - 1:] > 0
        else:
            gap = np.zeros(len(v), dtype=bool)
        idle = ~np.isfinite(v) & ~gap & np.array([r == ZERO_ACTIVITY for r in why], dtype=bool)
        out[coin] = (len(v), int(gap.sum()), int(idle.sum()), int((~np.isfinite(v) & ~gap & ~idle).sum()))
    return out


def check_real_data(cls, params, data=None, counts=None):
    """Once warm, a finite value on every bar where every input the component reads has a value (real_data_bars).
    `counts`: a dict filled with {coin: (bars, input missing, zero activity, without a value)} for the caller."""
    out = []
    for coin, (n, missing, idle, bad) in real_data_bars(cls, params, data).items():
        if counts is not None:
            counts[coin] = (n, missing, idle, bad)
        if bad:
            out.append(f"real data {params}: {coin}: {bad} of {n} bars without a finite value once warm, every input "
                       f"there ({missing} other bars with an input missing)")
    return out


def check_defaults(old_cls, new_cls, params, data=None):
    data = real_data(feeds=getattr(new_cls, "consumes_feeds", ())) if data is None else data   # with the feeds it reads
    out = []
    for coin, d in list(data.items())[:3]:
        a, b = values_on(old_cls, params, d), values_on(new_cls, params, d)
        if len(a) != len(b) or not all(same(x, y) for x, y in zip(a, b)):
            out.append(f"defaults {params}: {coin}: output changed")
    return out


def old_params(old_source, name):
    """The settings an older version of a class reads (self.parameters.get("..."))."""
    # the class's own lines: its `class` line and the blank or indented lines after it, up to the first top-level line
    # that is not the class's (E34, 2026-12-21: the same rule as the components step's class_source; before, up to the
    # next class, so a helper's `parameters.get` below a class counted as the class's)
    lines = old_source.split("\n")
    start = next((i for i, l in enumerate(lines) if l.startswith(f"class {name}(")), None)
    if start is None:
        return set()
    end = start + 1
    while end < len(lines) and (not lines[end].strip() or lines[end][0].isspace()):
        end += 1
    return set(re.findall(r"parameters\.get\(\s*[\"'](\w+)[\"']", "\n".join(lines[start:end])))


def check_new_setting(old_cls, new_cls, params, known, data=None):
    """A setting the old class does not read must change the output somewhere on real data."""
    new_keys = set(params) - set(known)
    if not new_keys:
        return []
    data = real_data(feeds=getattr(new_cls, "consumes_feeds", ())) if data is None else data   # with the feeds it reads
    base = {k: v for k, v in params.items() if k in known}
    for d in data.values():
        a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
        if len(a) != len(b) or not all(same(x, y) for x, y in zip(a, b)):
            return []
    return [f"new setting {sorted(new_keys)} {params}: the output equals the output without it on every bar of real "
            f"data: it changes nothing (rule 2: the answer is exists)"]


def check_catalogue(catalogue, components_file=COMPONENTS_FILE):
    classes = re.findall(r"^class (\w+)\(", Path(components_file).read_text(encoding="utf-8"), re.M)
    cat = Path(catalogue).read_text(encoding="utf-8")
    rows = cat[cat.index("## Component rows"):cat.index("## Variant patterns")]
    listed = re.findall(r"^\| `(\w+)` \|", rows, re.M)
    out = [f"catalogue: no row for {c}" for c in classes if c not in listed]
    out += [f"catalogue: {c} has {listed.count(c)} rows" for c in set(listed) if listed.count(c) > 1]
    out += [f"catalogue: a row for {c}, which is not a class" for c in set(listed) if c not in classes]
    m = re.search(r"There are (\d+) classes", cat)
    if not m or int(m.group(1)) != len(classes):
        out.append(f"catalogue: its class count says {m.group(1) if m else 'nothing'}, the file has {len(classes)}")
    return out


def load_spec(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_class_from_source(source, name):
    """A class from another version of strategy_components.py (the old defaults' check)."""
    ns = {"__name__": "old_strategy_components"}
    exec(compile(source, "old_strategy_components.py", "exec"), ns)
    return ns[name]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("spec", type=Path)
    a.add_argument("--real-data", action="store_true")
    a.add_argument("--old-source", type=Path, help="strategy_components.py before the change, for a replaced class")
    a.add_argument("--catalogue", type=Path)
    args = a.parse_args()
    spec = load_spec(args.spec)
    cls = getattr(SC, spec.CLASS)
    fails = []
    for p in spec.SETTINGS:
        fails += check_warmup(cls, p) + check_engine(cls, p)
    fails += check_hand(cls, spec.SETTINGS, spec.hand)
    if args.real_data:
        for p in spec.SETTINGS:
            counts = {}
            fails += check_real_data(cls, p, counts=counts)
            n, missing = sum(c[0] for c in counts.values()), sum(c[1] for c in counts.values())
            idle = sum(c[2] for c in counts.values())
            print(f"real data {p}: {n} bars checked on {len(counts)} coins, {missing} with an input missing "
                  f"(topic 77), {idle} undefined for zero activity (topic 81): no value allowed there")
    if args.old_source:
        old_text = args.old_source.read_text(encoding="utf-8")
        old = load_class_from_source(old_text, spec.CLASS)
        fails += check_defaults(old, cls, spec.SETTINGS[0])
        fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
    if args.catalogue:
        fails += check_catalogue(args.catalogue)
    for f in fails:
        print("FAIL " + f)
    print(f"{spec.CLASS}: {'every check passed' if not fails else f'{len(fails)} failure(s)'}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
