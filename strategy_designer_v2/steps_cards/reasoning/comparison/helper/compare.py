"""comparison (reasoning/comparison/card.md; common/comparison.md): one measure of a subject, split by fixed
dimensions, set against a baseline, on stated parts of the history, its expected outcomes read by the rule written.

    VENV_PYTHON reasoning/comparison/helper/compare.py SPEC.json --out RESULT.json [--python VENV_PYTHON]

Reads existing records only (no backtest, no model call, nothing changed). The same specification on the same records
gives the same file. Two layers: `load` reads the records into one table of observations (a strategy's part of a
portfolio day per coin, or a trade), and `compare` computes the result from it (pure: the tests give it hand-made
observations).

Ported, with their sources (code that sits only in a run's folder on another branch):
- `parts_of`: `runs/worst_falls/worst_falls.py`, `Book.parts` (branch measure-worst-falls), on common `Book`.
- `market_index`: `runs/market_regime_check/market_regime_check.py`, `closes` and `market`.
- `best_close`, `random_entry`: `runs/move_kept/move_kept.py`, `excursions` and `placebo` (branch measure-move-kept),
  reduced to the best close and the realised gain.
- `sign_test`: `runs/expiry_17/expiry_17.py` (branch test-expiry-17); `clustered_diff`: `runs/rise_breaks/rise_breaks.py`
  (branch measure-rise-breaks).

Why this cannot leak: it reads finished records and closes after the fact, for a comparison; every split read "at the
previous close" (the market's and the coin's regime) uses closes up to that close (the regime's own rule); a trade's
split is read at the close before its entry day; nothing here is read by a strategy.
"""
import argparse, gzip, json, math, sys, time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
REPO = STEPS.parents[1]
for _p in (STEPS / "common", STEPS / "orchestration/combine/helper", STEPS / "orchestration/portfolio_analysis/helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

WINDOWS = STEPS / "04_backtest/windows/research_2016.json"
ACCOUNT = 538.0            # the account the live portfolio's reference return is measured at (portfolio_book)
FALLS = 5                  # the deepest falls a `fall` split names (common/comparison.md: "by rank")
DRAWS = 5                  # random entries per trade (move_kept.py)
OLD_BEFORE = pd.Timestamp("2022-01-01")   # `coins: old`: data before 2022 (common/comparison.md)

# ---- the fixed lists (common/comparison.md) ------------------------------------------------------------------------
SUBJECTS = ("portfolio", "strategies", "trades")
DAY_MEASURES = ("mean", "sharpe", "correlation", "calmar", "worst_fall", "return", "share_of_losses", "points")
MEASURES = {"portfolio": DAY_MEASURES, "strategies": DAY_MEASURES, "trades": ("mean", "best_gain", "kept")}
SPLITS = ("period", "year", "window", "market", "market_regime", "market_regime.trend", "market_regime.agitation",
          "coin_regime", "coin_regime.trend", "coin_regime.agitation", "strategy", "coin", "side", "source_of_return",
          "fall", "coin_age", "bars_held", "box", "portfolio_day")
TRADES_ONLY = ("bars_held",)                                   # trades: 1, 2, 3 to 5, 6 or more bars
DAY_DIMS = ("period", "year", "window", "market", "market_regime", "market_regime.trend", "market_regime.agitation",
            "fall", "portfolio_day")                           # the splits that name days (the others name coins, sides, ...)
PERIOD_FILTERS = ("all", "before", "from")
COIN_FILTERS = ("all", "old")
SIDE_FILTERS = ("all", "long", "short")
BASELINES = {"portfolio": ("none", "holding", "other_part"), "strategies": ("none", "holding", "other_part"),
             "trades": ("none", "random_entry", "other_part")}
TESTS = ("none", "sign_across", "difference")
OPS = ("<", "<=", ">", ">=", "==", "within")
DEFAULTS = {"subject": None, "portfolio": None, "measure": None, "split": [],
            "filter": {"coins": "all", "sides": "all", "period": "all"},
            "baseline": "none", "parts": "all", "period_split": "2022-01-01", "test": "none", "seed": 0, "expected": []}


class Invalid(ValueError):
    """A specification value outside its fixed list."""


def _one_of(name, value, allowed):
    if value not in allowed:
        raise Invalid(f"invalid {name} {value!r}: allowed: {', '.join(map(str, allowed))}")


def read_spec(spec):
    """The specification with its defaults, every value checked against its fixed list (refused: Invalid). An
    `expected` key is accepted and ignored: the expected outcomes are the plan's (common/comparison.md)."""
    unknown = sorted(set(spec) - set(DEFAULTS))
    if unknown:
        raise Invalid(f"invalid key {unknown[0]!r}: allowed: {', '.join(DEFAULTS)}")
    s = {k: spec.get(k, v) for k, v in DEFAULTS.items()}
    s["filter"] = {**DEFAULTS["filter"], **(s["filter"] or {})}
    _one_of("subject", s["subject"], SUBJECTS)
    _one_of("measure", s["measure"], MEASURES[s["subject"]])
    split = s["split"] if isinstance(s["split"], list) else [s["split"]]
    allowed = SPLITS if s["subject"] == "trades" else tuple(d for d in SPLITS if d not in TRADES_ONLY)
    if len(split) > 2:
        raise Invalid(f"invalid split {split!r}: allowed: none, one or two of {', '.join(allowed)}")
    for d in split:
        _one_of(f"split for {s['subject']}", d, allowed)
    s["split"] = split
    _one_of("filter.coins", s["filter"]["coins"], COIN_FILTERS)
    _one_of("filter.sides", s["filter"]["sides"], SIDE_FILTERS)
    _one_of("filter.period", s["filter"]["period"], PERIOD_FILTERS)
    _one_of("baseline", s["baseline"], BASELINES[s["subject"]])
    _one_of("test", s["test"], TESTS)
    if s["parts"] != "all":
        p = s["parts"]
        if not (isinstance(p, dict) and set(p) == {"choose", "judge"} and all(len(p[k]) == 2 for k in p)):
            raise Invalid(f"invalid parts {p!r}: allowed: \"all\", or {{\"choose\": [start, end], \"judge\": [start, end]}}")
    try:
        pd.Timestamp(s["period_split"])
    except (ValueError, TypeError):
        raise Invalid(f"invalid period_split {s['period_split']!r}: allowed: a date, e.g. 2022-01-01")
    if not isinstance(s["seed"], int):
        raise Invalid(f"invalid seed {s['seed']!r}: allowed: an integer")
    s.pop("expected")
    return s


# ---- the arithmetic (ported; sources in the module's docstring) ----------------------------------------------------
def sign_test(lower, higher):
    """Two-sided binomial sign test, p = 1/2, ties left out."""
    n, k = lower + higher, min(lower, higher)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def clustered_diff(y, x, g):
    """The difference of means (x=1 minus x=0) and its t, standard error clustered by g (OLS y = a + b x)."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    X = np.column_stack([np.ones_like(x), x])
    XtX_inv = np.linalg.inv(X.T @ X)
    b = XtX_inv @ X.T @ y
    e = y - X @ b
    S = np.zeros((2, 2))
    for _, idx in pd.Series(np.arange(len(y))).groupby(np.asarray(g)).groups.items():
        s = X[idx].T @ e[idx]
        S += np.outer(s, s)
    G = len(set(np.asarray(g)))
    V = XtX_inv @ S @ XtX_inv * G / (G - 1)
    return float(b[1]), float(b[1] / math.sqrt(V[1, 1])) if V[1, 1] > 0 else float("nan")


def day_measure(series, name):
    """A daily series' measure, its days in order (portfolio_book.measures' formulas); None when undefined."""
    x = series.sort_index().to_numpy(float)
    if len(x) == 0:
        return None
    if name == "points":
        return float(100 * x.sum())        # points of return, added (common/portfolio_gap.md): the cells sum to the whole
    if name == "mean":
        return float(x.mean())
    if name == "sharpe":
        sd = x.std(ddof=1) if len(x) > 1 else 0.0
        return float(x.mean() / sd * math.sqrt(365)) if sd > 0 else None
    eq = np.cumprod(1 + x)
    fall = float((1 - eq / np.maximum.accumulate(eq)).max())
    if name == "worst_fall":
        return fall
    if name == "return":
        return float(eq[-1] - 1)
    if name == "calmar":
        yearly = float(eq[-1] ** (365 / len(x)) - 1) if eq[-1] > 0 else -1.0
        return yearly / fall if fall > 0 else None
    raise ValueError(name)


def trade_measure(t, name, realised="realised", best="best_gain"):
    """A set of trades' measure: mean realised, mean best gain, or kept (sum realised / sum of best gains over 0)."""
    t = t.dropna(subset=[realised, best])
    if t.empty:
        return None
    if name == "mean":
        return float(t[realised].mean())
    if name == "best_gain":
        return float(t[best].mean())
    den = float(t[best].clip(lower=0).sum())
    return float(t[realised].sum() / den) if den > 0 else None


def episodes(days):
    """Separate stretches of consecutive calendar days."""
    d = pd.DatetimeIndex(sorted(set(days)))
    return int(len(d) and 1 + (np.diff(d.values).astype("timedelta64[D]").astype(int) > 1).sum())


# ---- the records (load) --------------------------------------------------------------------------------------------
def parts_of(B):
    """Per (day, coin) row and strategy: its part of the day's portfolio return after measured costs (the parts of a
    day sum to Book.daily()), its allocation (weight x previous-close position x multiplier, signed), both / the day's
    coins, and whether its record has that coin-day."""
    import backtest as bt
    w = pd.Series(B.weights).reindex(B.R.columns).fillna(0.0)
    have = B.R.notna()
    m = B.m[:, None]
    Rw = B.R.fillna(0.0) * w * m
    Tw = (B.T * w).where(have, 0.0) * m
    Aw = (B.P * w).where(have, 0.0) * m
    keep = (have & (w > 0)).any(axis=1)
    gross = Rw + Tw * B.engine[:, None]
    alloc = Aw.sum(axis=1)
    _, ratio = bt.units(alloc, B.money, B.unit)
    held = alloc.abs() > 1e-12
    notional = (alloc.abs() * B.money)[held].groupby(B.coin[held.to_numpy()]).median()
    size = {c: bt.order_size(notional.get(c, 0)) for c in set(B.coin)}
    meas = np.array([B.venue[c]["fee"] + 0.5 * B.venue[c]["spread"] + B.venue[c][f"slip{size[c]}"] for c in B.coin])
    part = gross.mul(ratio, axis=0) - Tw.mul(ratio.abs() * meas, axis=0)
    part, Aw, have = part[keep], Aw[keep], (have & (w > 0))[keep]
    nd = part.groupby(level="day").size().reindex(part.index.get_level_values("day")).to_numpy()[:, None]
    return part / nd, Aw / nd, have


def market_index(coins):
    """The equal-weight index of the coins (each coin's close-to-close return from its own file, their mean per day)."""
    import portfolio_book as pb
    rets = {}
    for c in coins:
        d = pd.read_csv(pb.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
        d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        rets[c] = d.drop_duplicates("day").set_index("day").close.sort_index().astype(float).pct_change(fill_method=None)
    m = pd.concat(rets, axis=1).sort_index().mean(axis=1, skipna=True).dropna()
    return (1 + m).cumprod()


def market_regime_prev(coins):
    """The market's regime (the regime rule on the index) at the previous close, by day."""
    import regime
    return regime.coin_regime(market_index(coins)).shift(1)


def coin_regime_prev(pairs):
    """Each (day, coin)'s own daily regime at the previous close: trend, agitation, regime (unknown when either is)."""
    import regime
    out = []
    for c, g in pairs.groupby("coin"):
        st = regime.bar_states(c + "USD", "1d")
        at = st.reindex(pd.DatetimeIndex(g.day.to_numpy()) - pd.Timedelta("1D"))
        t = at[regime.COLUMNS["trend"]].fillna(regime.UNKNOWN).to_numpy()
        a = at[regime.COLUMNS["agitation"]].fillna(regime.UNKNOWN).to_numpy()
        out.append(pd.DataFrame({"day": g.day.to_numpy(), "coin": c, "trend": t, "agitation": a}))
    r = pd.concat(out, ignore_index=True)
    r["regime"] = np.where((r.trend != regime.UNKNOWN) & (r.agitation != regime.UNKNOWN), r.trend + " " + r.agitation,
                           regime.UNKNOWN)
    return r


def windows():
    w = json.loads(WINDOWS.read_text())
    return [(i + 1, pd.Timestamp(x["test"]["start"]), pd.Timestamp(x["test"]["end"])) for i, x in enumerate(w)]


def old_coins(coins):
    import portfolio_book as pb
    out = set()
    for c in coins:
        d = pd.read_csv(pb.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp"], nrows=1)
        if pd.Timestamp(d.timestamp.iloc[0]).tz_localize(None) < OLD_BEFORE:
            out.add(c)
    return out


def sources_of(rows, keys, short):
    import analyse_portfolio as ap
    out = {}
    for k in keys:
        s = str(ap.category_of(rows[k]).get("source_of_return") or "")
        names = [x.strip() for x in s.split("+") if x.strip() in ("trend", "reversal", "seasonality")]
        out[short(k)] = names or ["none named"]
    return out


def prices(coin, bar, cache={}):
    import portfolio_book as pb
    if (coin, bar) not in cache:
        p = pd.read_csv(pb.DATA / f"kraken_{coin}USD_{bar}.csv", usecols=["timestamp", "high", "low", "close"])
        p["timestamp"] = pd.to_datetime(p.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
        cache[(coin, bar)] = p.drop_duplicates("timestamp").sort_values("timestamp").reset_index(drop=True)
    return cache[(coin, bar)]


def best_close(t, px):
    """Per trade: the best close after the entry bar up to the exit bar, in the trade's direction, from the entry
    price (%), and the bars held; NaN when the price file has no matching bar."""
    idx = pd.Series(np.arange(len(px)), index=px.timestamp)
    ei, xi = idx.reindex(t.entry_time).to_numpy(), idx.reindex(t.exit_time).to_numpy()
    cl = px.close.to_numpy(float)
    best, held = np.full(len(t), np.nan), np.full(len(t), np.nan)
    for j, (e, x, p, d) in enumerate(zip(ei, xi, t.entry_price.to_numpy(float), t.direction.to_numpy())):
        if np.isnan(e) or np.isnan(x) or x <= e:
            continue
        e, x = int(e), int(x)
        c = cl[e + 1: x + 1] / p - 1 if d == "long" else 1 - cl[e + 1: x + 1] / p
        best[j], held[j] = 100 * c.max(), x - e
    return best, held


def random_entry(t, px, bounds, rng, draws=DRAWS):
    """Per trade: the same coin, side and bars held, entered at a random bar of the same test window (`draws` times,
    their mean), from the bar's close, no fees: (realised %, best close %)."""
    ts, cl = px.timestamp.to_numpy(), px.close.to_numpy(float)
    out = np.full((len(t), 2), np.nan)
    for j, (et, n, d) in enumerate(zip(t.entry_time.to_numpy(), t.bars_held.to_numpy(), t.direction.to_numpy())):
        if np.isnan(n):
            continue
        n = int(n)
        w = np.searchsorted(bounds[0], et, side="right") - 1
        if w < 0:
            continue
        a, b = np.searchsorted(ts, bounds[0][w]), np.searchsorted(ts, bounds[1][w]) - 1 - n
        if b <= a:
            continue
        acc = []
        for e in rng.integers(a, b + 1, draws):
            c = cl[e + 1: e + n + 1] / cl[e] - 1 if d == "long" else 1 - cl[e + 1: e + n + 1] / cl[e]
            acc.append((100 * c[-1], 100 * c.max()))
        out[j] = np.mean(acc, axis=0)
    return out


def trades_of(B, seed, need_random):
    """Every engine trade of the portfolio's strategies on the coins Book reads them on (the first record source that
    holds the coin), with its best close and, when asked, its random entries."""
    import backtest as bt
    import portfolio_book as pb
    import regime
    rng = np.random.default_rng(seed)
    w = json.loads(WINDOWS.read_text())
    bounds = (pd.to_datetime([x["test"]["start"] for x in w]).to_numpy(),
              (pd.DatetimeIndex(pd.to_datetime([x["test"]["end"] for x in w])) + pd.Timedelta("1D")).to_numpy())
    have = B.R.notna()
    parts, missing = [], 0
    for k in sorted(k for k, v in B.weights.items() if v > 0):
        coins = sorted(set(have.index[have[k].to_numpy()].get_level_values("coin").str[:-3]))
        for c in coins:
            import record_files as rf      # the per-period files, loose or packed (common/record_files.py)
            rec = next((r for r, cs in bt.record_sources(B.rows[k]) if c in cs and f"{c}USD" in rf.coins(r)), None)
            f = f"{c}USD/windows/trade_diagnostics.json.gz"
            if rec is None or not rf.exists(rec, f):
                missing += 1
                continue
            t = pd.DataFrame(json.loads(gzip.decompress(rf.read_bytes(rec, f)))["trades"])
            if t.empty:
                continue
            t["entry_time"] = pd.to_datetime(t.entry_time).dt.tz_localize(None)
            t["exit_time"] = pd.to_datetime(t.exit_time).dt.tz_localize(None)
            t = t.drop_duplicates(["direction", "entry_time"]).sort_values("entry_time").reset_index(drop=True)
            px = prices(c, regime.record_bar(rec))
            t["best_gain"], t["bars_held"] = best_close(t, px)
            if need_random:
                t[["pl_realised", "pl_best_gain"]] = random_entry(t, px, bounds, rng)
            parts.append(pd.DataFrame({"day": t.entry_time.dt.normalize(), "coin": c, "member_key": k,
                                       "side": t.direction, "bars_held": t.bars_held, "realised": t.realized_return.astype(float),
                                       "best_gain": t.best_gain,
                                       "pl_realised": t.get("pl_realised", np.nan), "pl_best_gain": t.get("pl_best_gain", np.nan)}))
    t = pd.concat(parts, ignore_index=True)
    t["member"] = t.member_key.map(pb.short) + " " + t.side
    t["strategy"] = t.member_key.map(pb.short)
    return t.drop(columns="member_key"), missing


def load(s):
    """The observations and the facts the specification's splits and baseline need, from the records."""
    import portfolio_book as pb
    import update
    B = pb.Book(ACCOUNT, s["portfolio"] or pb.LIVE)
    part, alloc, have = parts_of(B)
    daily = part.sum(axis=1).groupby(level="day").sum()
    data = SimpleNamespace(portfolio_day=daily, windows=windows(), checks={})
    data.checks["parts_sum_vs_book_daily"] = float((daily - B.daily().reindex(daily.index)).abs().max())
    ix = part.index
    pairs = pd.DataFrame({"day": ix.get_level_values("day"), "coin": ix.get_level_values("coin").str[:-3]})
    coins = sorted(pairs.coin.unique())
    if s["subject"] == "trades":
        obs, missing = trades_of(B, s["seed"], s["baseline"] == "random_entry")
        data.checks["strategy_coins_without_trade_diagnostics"] = missing
        data.checks["trades_without_price_bar"] = int(obs.best_gain.isna().sum())
    else:
        books = list(part.columns)
        short = [pb.short(b) for b in books]
        P = B.P.reindex(ix).to_numpy()
        obs = pd.DataFrame({"day": np.repeat(pairs.day.to_numpy(), len(books)),
                            "coin": np.repeat(pairs.coin.to_numpy(), len(books)),
                            "strategy": np.tile(short, len(ix)), "value": part.to_numpy().ravel(),
                            "position": np.abs(alloc.to_numpy()).ravel(),
                            "side": np.where(P > 0, "long", np.where(P < 0, "short", "flat")).ravel(),
                            "_have": have.to_numpy().ravel()})
        obs = obs[obs._have].drop(columns="_have").reset_index(drop=True)
        obs["member"] = "portfolio" if s["subject"] == "portfolio" else obs.strategy
    hold = pd.concat({c: update.close_to_close(c + "USD") for c in coins}, names=["coin", "day"])
    data.hold = hold.swaplevel().reindex(pd.MultiIndex.from_frame(pairs[["day", "coin"]]))
    dims = {d.split(".")[0] for d in s["split"]}
    if "market_regime" in dims:
        data.market_regime = market_regime_prev([c[:-3] for c in B.file["coins"]])
    if dims & {"coin_regime", "box"}:
        data.coin_regime = coin_regime_prev(obs[["day", "coin"]].drop_duplicates())
        data.checks["coin_days_without_regime"] = int((data.coin_regime.regime == "unknown").sum())
    if "source_of_return" in dims:
        data.sources = sources_of(B.rows, [k for k, v in B.weights.items() if v > 0], pb.short)
    if s["filter"]["coins"] == "old" or "coin_age" in dims:
        data.old = old_coins(coins)
    return obs, data


# ---- the comparison (pure) -----------------------------------------------------------------------------------------
def falls_of(day, n=FALLS):
    """The n deepest falls of a daily return series (portfolio_book.falls): {day: "fall k"}, the days from the day
    after each peak to its trough."""
    import portfolio_book as pb
    out = {}
    for k, f in enumerate(pb.falls(day.sort_index(), n), 1):
        for d in pd.date_range(pd.Timestamp(f["peak"]) + pd.Timedelta("1D"), pd.Timestamp(f["trough"])):
            out[d] = f"fall {k}"
    return out


def label(obs, data, dim, s, falls):
    """Each observation's value of one split dimension."""
    day = obs.day
    if dim == "period":
        return np.where(day < pd.Timestamp(s["period_split"]), "before", "from")
    if dim == "year":
        return day.dt.year.astype(str).to_numpy()
    if dim in ("window", "market"):
        wn = pd.Series(None, index=obs.index, dtype=object)
        for n, a, b in data.windows:
            wn[(day >= a) & (day <= b)] = n
        if dim == "window":
            return wn.map(lambda n: None if n is None else f"w{n}").to_numpy()
        hd = data.hold.groupby(level="day").mean()
        kind = {}
        for n, a, b in data.windows:
            h = hd[(hd.index >= a) & (hd.index <= b)].dropna()
            r = float(np.prod(1 + h.to_numpy()) - 1) if len(h) else 0.0
            kind[n] = "up" if r > 0 else ("down" if r < 0 else None)
        return wn.map(lambda n: kind.get(n)).to_numpy()
    if dim.startswith("market_regime"):
        el = dim.split(".")[1] if "." in dim else "regime"
        return data.market_regime[el].reindex(pd.DatetimeIndex(day)).fillna("unknown").to_numpy()
    if dim == "box":                                                # the coin's regime at the previous close, the side held
        m = obs[["day", "coin"]].merge(data.coin_regime, on=["day", "coin"], how="left")
        return (m.regime.fillna("unknown") + ", " + obs.side.to_numpy()).to_numpy()
    if dim == "portfolio_day":                                      # the portfolio's own day: a day of loss or of gain
        r = data.portfolio_day.reindex(pd.DatetimeIndex(day)).to_numpy(float)
        return np.where(r < 0, "loss day", np.where(r > 0, "gain day", "flat day"))
    if dim.startswith("coin_regime"):
        el = dim.split(".")[1] if "." in dim else "regime"
        m = obs[["day", "coin"]].merge(data.coin_regime, on=["day", "coin"], how="left")
        return m[el].fillna("unknown").to_numpy()
    if dim in ("strategy", "coin", "side"):
        return obs[dim].to_numpy()
    if dim == "source_of_return":
        return obs.strategy.map(data.sources).to_numpy()            # a list: exploded after
    if dim == "fall":
        return day.map(lambda d: falls.get(d, "outside")).to_numpy()
    if dim == "coin_age":
        return np.where(obs.coin.isin(data.old), "old", "new")
    if dim == "bars_held":
        n = obs.bars_held
        return np.select([n == 1, n == 2, (n >= 3) & (n <= 5), n >= 6], ["1", "2", "3 to 5", "6 or more"], None)
    raise ValueError(dim)


def _key(v):
    """Natural order: w2 before w10, fall 1 before outside."""
    s = str(v)
    digits = "".join(ch for ch in s if ch.isdigit())
    return (s.rstrip("0123456789 "), int(digits) if digits else -1, s)


def _r(x, nd=8):
    return None if x is None or (isinstance(x, float) and not math.isfinite(x)) else round(float(x), nd)


def table(obs, data, s, falls):
    """One table: rows (cell x member) and tests (per cell)."""
    days_subject = s["subject"] != "trades"
    obs = obs.copy()
    for d in s["split"]:
        obs[d] = label(obs, data, d, s, falls)
    if "source_of_return" in s["split"]:
        obs = obs.explode("source_of_return")
    obs = obs.dropna(subset=s["split"])
    cut = pd.Timestamp(s["period_split"])
    hold = data.hold if days_subject else None
    rows, tests = [], []
    other = s["baseline"] == "other_part"
    dd = [d for d in s["split"] if d in DAY_DIMS]
    nd = [d for d in s["split"] if d not in DAY_DIMS]
    whole = wholes(obs, s, dd, nd, cut) if days_subject and s["measure"] in ("share_of_losses", "correlation") else {}
    cells = obs.groupby(s["split"], sort=False) if s["split"] else [((), obs)]
    for cell, c in sorted(cells, key=lambda kv: [_key(v) for v in (kv[0] if isinstance(kv[0], tuple) else (kv[0],))]):
        cell = cell if isinstance(cell, tuple) else (cell,)
        where = dict(zip(s["split"], cell))
        outside = obs.drop(c.index.unique()) if s["test"] == "difference" and s["baseline"] == "none" else None
        side_of = {}
        if s["baseline"] == "other_part":
            side_of = {"m": c[c.day >= cut], "b": c[c.day < cut]}
        else:
            side_of = {"m": c, "b": None}
        cell_rows, ys, xs, gs = [], [], [], []
        members = sorted(c.member.unique(), key=_key)
        by_m = {k: dict(tuple(x.groupby("member"))) if x is not None else {} for k, x in side_of.items()}
        empty = c.iloc[:0]
        out_m = dict(tuple(outside.groupby("member"))) if outside is not None else {}
        gk = tuple(where[d] for d in dd)
        for m in members:
            x = by_m["m"].get(m, empty)
            b = by_m["b"].get(m, empty) if side_of["b"] is not None else None
            row = {**where, "member": m}
            if days_subject:
                ser = x.groupby("day").value.sum()
                if s["baseline"] == "holding":
                    bser = hold.reindex(pd.MultiIndex.from_frame(x[["day", "coin"]].drop_duplicates())).groupby(level="day").mean().dropna()
                elif s["baseline"] == "other_part":
                    bser = b.groupby("day").value.sum()
                else:
                    bser = None
                k = tuple(where[d] for d in nd) + (m,)
                if s["measure"] == "share_of_losses":
                    meas, pos = whole["m"]["share"].get((gk, k), (None, None)) if len(x) else (None, None)
                    row["share_of_positions"] = _r(pos)
                    base = whole["b"]["share"].get((gk, k), (None, None))[0] if other and len(b) else None
                    if other:
                        row["baseline_share_of_positions"] = _r(whole["b"]["share"].get((gk, k), (None, None))[1]) if len(b) else None
                elif s["measure"] == "correlation":
                    meas = correlation(ser, bser if s["baseline"] == "holding" else whole["m"]["day"].get(gk))
                    base = correlation(bser, whole["b"]["day"].get(gk)) if other else None
                else:
                    meas = day_measure(ser, s["measure"])
                    base = day_measure(bser, s["measure"]) if bser is not None else None
                row.update(days=int(ser.size), episodes=episodes(ser.index))
                if bser is not None:
                    row["baseline_days"] = int(bser.size)
                y1 = ser
                if s["baseline"] == "none" and outside is not None:
                    y0 = out_m.get(m, empty).groupby("day").value.sum()
                else:
                    y0 = bser
            else:
                meas = trade_measure(x, s["measure"])
                if s["baseline"] == "random_entry":
                    base = trade_measure(x, s["measure"], "pl_realised", "pl_best_gain")
                    row["baseline_trades"] = int(x[["pl_realised", "pl_best_gain"]].notna().all(axis=1).sum())
                elif s["baseline"] == "other_part":
                    base = trade_measure(b, s["measure"])
                    row["baseline_trades"] = int(len(b))
                else:
                    base = None
                row.update(trades=int(len(x)), days=int(x.day.nunique()), episodes=episodes(x.day))
                col = "best_gain" if s["measure"] == "best_gain" else "realised"
                y1 = x.set_index("day")[col].dropna()
                if s["baseline"] == "random_entry":
                    y0 = x.set_index("day")["pl_" + col].dropna()
                elif s["baseline"] == "other_part":
                    y0 = b.set_index("day")[col].dropna()
                elif outside is not None:
                    y0 = out_m.get(m, empty).set_index("day")[col].dropna()
                else:
                    y0 = None
            row.update(measure=_r(meas), baseline=_r(base),
                       difference=_r(meas - base) if meas is not None and base is not None else None)
            cell_rows.append(row)
            if s["test"] == "difference" and y0 is not None:
                ys += [y1.to_numpy(float), y0.to_numpy(float)]
                xs += [np.ones(len(y1)), np.zeros(len(y0))]
                gs += [np.asarray(y1.index), np.asarray(y0.index)]
        for r in cell_rows:
            r["members"] = len(cell_rows)
        rows += cell_rows
        if s["test"] == "sign_across":
            ref = [(r["measure"], r["baseline"] if s["baseline"] != "none" else 0.0) for r in cell_rows]
            ref = [(a, b) for a, b in ref if a is not None and b is not None]
            lo = sum(a < b for a, b in ref)
            hi = sum(a > b for a, b in ref)
            tests.append({**where, "lower": lo, "higher": hi, "ties": len(ref) - lo - hi,
                          "higher_share": _r(hi / (lo + hi), 4) if lo + hi else None, "p": _r(sign_test(lo, hi), 6),
                          "members": len(ref)})
        elif s["test"] == "difference":
            if ys and sum(map(len, xs)):
                y, xx, g = np.concatenate(ys), np.concatenate(xs), np.concatenate(gs)
                ok = 0 < xx.sum() < len(xx) and len(set(g)) > 1
                diff, t = clustered_diff(y, xx, g) if ok else (None, None)
                tests.append({**where, "difference": _r(diff), "t": _r(t, 4), "n": int(xx.sum()),
                              "baseline_n": int(len(xx) - xx.sum()), "clusters": int(len(set(g)))})
            else:
                tests.append({**where, "difference": None, "t": None, "n": 0, "baseline_n": 0, "clusters": 0})
    return {"rows": rows, "tests": tests}


def wholes(obs, s, dd, nd, cut):
    """Per side (m: the measure's days; b: the days before the period split, for other_part) and per value of the
    day-naming splits (`DAY_DIMS`): the subject's daily return on those days (all members, every other split value:
    the whole a correlation is read against), and each (other split values, member)'s share of the subject's losses
    and of its positions there (common/comparison.md: "a member's share of the subject's losses on the days split")."""
    sides = {"m": obs[obs.day >= cut], "b": obs[obs.day < cut]} if s["baseline"] == "other_part" else {"m": obs}
    out = {}
    for side, x in sides.items():
        share, day = {}, {}
        for gk, g in (x.groupby(dd, sort=False) if dd else [((), x)]):
            gk = gk if isinstance(gk, tuple) else (gk,)
            day[gk] = g.drop_duplicates(["day", "coin", "strategy"]).groupby("day").value.sum()   # once per part
            pm, pos = g.groupby(nd + ["member"]).value.sum(), g.groupby(nd + ["member"]).position.sum()
            gross, tot = float(-pm[pm < 0].sum()), float(pos.sum())
            for k in pm.index:
                kk = k if isinstance(k, tuple) else (k,)
                share[(gk, kk)] = (float(-pm[k] / gross) if pm[k] < 0 and gross > 0 else 0.0,
                                   float(pos[k] / tot) if tot > 0 else None)
        out[side] = {"share": share, "day": day}
    return out


def correlation(a, b):
    """The correlation of two daily series on their common days; None under 3 common days or with no spread."""
    if a is None or b is None:
        return None
    j = a.index.intersection(b.index)
    if len(j) < 3:
        return None
    x, y = a[j].to_numpy(float), b[j].to_numpy(float)
    return float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else None


def read_expected(expected, tables):
    """Each outcome with `met` by its conditions (all must hold; a condition on no row is not met)."""
    out = []
    for o in expected:
        conds = []
        for c in o.get("when", []):
            t = tables.get(c.get("table", next(iter(tables))), {"rows": [], "tests": []})[c.get("in", "rows")]
            hit = [r for r in t if all(str(r.get(k)) == str(v) for k, v in c.get("where", {}).items())]
            v = hit[0].get(c["column"]) if len(hit) == 1 else None
            op, want = c["op"], c["value"]
            ok = v is not None and {"<": lambda: v < want, "<=": lambda: v <= want, ">": lambda: v > want,
                                    ">=": lambda: v >= want, "==": lambda: v == want,
                                    "within": lambda: want[0] <= v <= want[1]}[op]()
            conds.append({**c, "actual": v, "rows_matched": len(hit), "met": bool(ok)})
        out.append({"outcome": o.get("outcome"), "met": all(x["met"] for x in conds) if conds else None,
                    "conditions": conds})
    return out


def compare(s, obs, data):
    """The result of a checked specification on its observations."""
    if s["filter"]["coins"] == "old":
        obs = obs[obs.coin.isin(data.old)]
    if s["filter"]["sides"] != "all":
        obs = obs[obs.side == s["filter"]["sides"]]
    if s["filter"]["period"] != "all":
        before = obs.day < pd.Timestamp(s["period_split"])
        obs = obs[before if s["filter"]["period"] == "before" else ~before]
    ranges = {"all": (None, None)} if s["parts"] == "all" else {k: tuple(map(pd.Timestamp, s["parts"][k])) for k in ("choose", "judge")}
    tables = {}
    for name, (a, b) in ranges.items():
        sel = obs if a is None else obs[(obs.day >= a) & (obs.day <= b)]
        pday = data.portfolio_day if a is None else data.portfolio_day[(data.portfolio_day.index >= a) & (data.portfolio_day.index <= b)]
        falls = falls_of(pday) if "fall" in s["split"] else {}
        tables[name] = table(sel.reset_index(drop=True), data, s, falls)
        if falls:
            tables[name]["falls"] = [{"fall": f"fall {k}", **f} for k, f in enumerate(__import__("portfolio_book").falls(pday.sort_index(), FALLS), 1)]
    spec = {k: v for k, v in s.items()}
    return {"spec": spec, "tables": tables,
            "checks": {k: _r(v, 12) if isinstance(v, float) else v for k, v in sorted(data.checks.items())}}


def run(spec):
    s = read_spec(spec)
    obs, data = load(s)
    return compare(s, obs, data)


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("spec", type=Path)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--python")
    x = a.parse_args(argv)
    t0 = time.time()
    try:
        s = read_spec(json.loads(x.spec.read_text()))
    except Invalid as e:
        print(e, file=sys.stderr)
        return 2
    obs, data = load(s)
    res = compare(s, obs, data)
    x.out.parent.mkdir(parents=True, exist_ok=True)
    x.out.write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(f"{x.out}: {sum(len(t['rows']) for t in res['tables'].values())} rows; {time.time() - t0:.1f} s")
    return 0


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    sys.exit(main())
