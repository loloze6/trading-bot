"""Rise breaks (runs/RISE_BREAKS_RUN.md): what, known at the previous close, comes before the losing days of the live
portfolio's two recurring losers (001-01.a1.c1, 018-05.b1)? Nine conditions fixed in the card, each holding in its
extreme fifth (cutoff on the strategy's 2016-21 days); chosen on 2016-21 (negative difference, day-clustered t <= -2,
the 2 lowest t), read unchanged on 2022-26; then the live portfolio with the strategy's position halved when a chosen
condition holds (the cost of changing the scale included), against no change.

    VENV_PYTHON rise_breaks.py [--account 538]

Writes in this folder: result.json, conditions.csv, portfolio.csv.
The live portfolio's arithmetic (`Book`) is copied from runs/worst_falls/worst_falls.py (branch measure-worst-falls),
with one addition: a scale per (coin-day, strategy), and the trade a change of scale makes.
Why this cannot leak: every condition reads daily closes of bars up to d-1 (Kraken daily bars are labelled by their
open and close at 23:59:59 UTC, so bar d-1's close is day d's previous close) and the strategy's returns up to day d-1;
the cutoffs and the choice are made on 2016-21 only and read unchanged on 2022-26; the scale of day d is decided from
those, before day d's return.
"""
import argparse, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
for p in (REPO / "live_preparation/coin_choice/helper", STEPS / "common", STEPS / "orchestration/combine/helper"):
    sys.path.insert(0, str(p))
import pinned  # noqa: E402

PORTFOLIO = REPO / "trading-bot/portfolios/v8_24coins/portfolio.json"
DATA = REPO / "trading-bot/local_data"
DAILY = STEPS / "runs/stage5_mock/expected_range.daily.csv.gz"
SPLIT = pd.Timestamp("2022-01-01")
SCALE = 0.5
STRATS = {"A": "paying_rerun_run__001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d",
          "B": "paying_rerun_run__018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h"}
# (name, direction): "high" holds in the top fifth, "low" in the bottom fifth (the card's table)
CONDITIONS = [("1 fall from 20-day high", "high"), ("2 coin 3-day return", "low"), ("3 coin 20-day return", "high"),
              ("4 coin vol 10d / 60d", "high"), ("5 market 3-day return", "low"), ("6 share of coins falling", "high"),
              ("7 BTC 3-day return", "low"), ("8 strategy's last 5 days", "low"), ("9 position age", "high")]


def short(k):
    parts = k.split("__", 1)[1].rsplit("_", 1)[0].split(".")
    return ".".join(p.split("_")[0] for p in parts)


# ---- the live portfolio (worst_falls.py's Book, with a scale per strategy) -----------------------------------------
class Book:
    def __init__(self, account):
        import backtest as bt
        import coin_choice
        p = json.loads(PORTFOLIO.read_text())
        self.coins = [c[:-3] for c in p["coins"]]
        venue = coin_choice.venue_table(STEPS / "runs/coin_choice_replay")
        cd, self.weights = bt.coin_days(p["research_version"], self.coins)
        _, self.rows = bt.version_books(p["research_version"])
        cd = cd[cd.coin.isin([c + "USD" for c in self.coins])]
        self.R = cd.pivot_table(index=["day", "coin"], columns="book", values="ret")
        ix = self.R.index
        self.P = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_pos").reindex(ix).fillna(0)
        self.T = cd.pivot_table(index=["day", "coin"], columns="book", values="turn").reindex(ix).fillna(0)
        coin = ix.get_level_values("coin").str[:-3]
        self.coin = np.asarray(coin)
        cs = p["coin_scaling"]
        mult = {c: p["size"] * cs["coin_scalar"].get(c + "USD", cs["default_scalar"]) * cs["correlation_factor"] for c in self.coins}
        self.m = np.array([mult[c] for c in coin])
        self.engine = np.array([bt.engine_cost(c) for c in coin])
        self.money = account / len(self.coins)
        closes = {c: bt.prev_close(c) for c in set(coin)}
        self.unit = pd.Series([closes[c].get(d, np.nan) * venue[c]["step"] for (d, _), c in zip(ix, coin)], index=ix)
        self.venue = venue

    def prev_scale(self, K):
        """The scale of the same coin's previous calendar day (1 when that day is not in the index)."""
        day = pd.DatetimeIndex(self.R.index.get_level_values("day"))
        coin = self.R.index.get_level_values("coin")
        prev = pd.MultiIndex.from_arrays([day - pd.Timedelta("1D"), coin], names=["day", "coin"])
        return K.reindex(prev).fillna(1.0).set_axis(self.R.index)

    def daily(self, w, K=None):
        """The portfolio's daily return after measured costs; K: a scale per (coin-day, strategy), default 1. A change
        of scale on a held position is a trade of |change| x the previous-close position, charged at the measured cost
        (it was never charged by the engine, so its engine cost is not added back)."""
        import backtest as bt
        w = pd.Series(w).reindex(self.R.columns).fillna(0.0)
        K = pd.DataFrame(1.0, index=self.R.index, columns=self.R.columns) if K is None else K
        have = self.R.notna()
        m = self.m[:, None]
        Rw = self.R.fillna(0.0) * K * w * m
        Te = (self.T * K * w).where(have, 0.0) * m                      # the recorded trades, scaled
        extra = ((K - self.prev_scale(K)).abs() * self.P.abs() * w).where(have, 0.0) * m
        Aw = (self.P * K * w).where(have, 0.0) * m
        keep = (have & (w > 0)).any(axis=1)
        gross = (Rw + Te * self.engine[:, None]).sum(axis=1)
        turn = (Te + extra).sum(axis=1)
        alloc = Aw.sum(axis=1)
        u, ratio = bt.units(alloc, self.money, self.unit)
        held = alloc.abs() > 1e-12
        notional = (alloc.abs() * self.money)[held].groupby(self.coin[held.to_numpy()]).median()
        size = {c: bt.order_size(notional.get(c, 0)) for c in set(self.coin)}
        meas = np.array([self.venue[c]["fee"] + 0.5 * self.venue[c]["spread"] + self.venue[c][f"slip{size[c]}"] for c in self.coin])
        net = gross * ratio - turn * ratio.abs() * meas
        return net[keep].groupby(level="day").mean()

    def factors_fall(self, w, K=None, start=None):
        """The worst fall at the factors as the file's sizing_source measured it (common records' coins), with the
        records' returns and positions scaled by K."""
        import coins as coin_rules
        import sizing as sz
        common = [c + "USD" for c in coin_rules.portfolio_group()]
        on = self.R.index.get_level_values("coin").isin(common)
        if start is not None:
            on &= self.R.index.get_level_values("day") >= start
        K = pd.DataFrame(1.0, index=self.R.index, columns=self.R.columns) if K is None else K
        R, P = (self.R * K)[on], (self.P * K)[on]
        ww = pd.Series(w).reindex(R.columns).fillna(0.0)
        cols = R.columns[ww > 0]
        return sz.factors(R[cols], P[cols], ww[cols], [c + "USD" for c in self.coins])["worst_fall_at_the_factors"]


def measures(day):
    eq = (1 + day).cumprod()
    yearly = float(eq.iloc[-1] ** (365 / len(day)) - 1)
    wf = float((1 - eq / eq.cummax()).max())
    return {"yearly": round(yearly, 4), "worst_fall": round(wf, 4), "calmar": round(yearly / wf, 3)}


# ---- the conditions' measures, at the previous close ---------------------------------------------------------------
def closes(coins):
    out = {}
    for c in coins:
        d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
        d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        out[c] = d.drop_duplicates("day").set_index("day").close.sort_index()
    return pd.DataFrame(out).asfreq("D")         # calendar days; a missing close stays missing


def market_measures(C):
    """Per day d (the row): measures known at the previous close (bar d-1). Coin measures per coin (columns)."""
    r1 = C.pct_change(fill_method=None)
    m = {
        "1 fall from 20-day high": 1 - C / C.rolling(20, min_periods=20).max(),
        "2 coin 3-day return": C / C.shift(3) - 1,
        "3 coin 20-day return": C / C.shift(20) - 1,
        "4 coin vol 10d / 60d": r1.rolling(10, min_periods=10).std() / r1.rolling(60, min_periods=60).std(),
    }
    mk3 = (C / C.shift(3) - 1).mean(axis=1, skipna=True)
    falling = (r1 < 0).sum(axis=1) / r1.notna().sum(axis=1).replace(0, np.nan)
    btc3 = C["BTC"] / C["BTC"].shift(3) - 1
    # shift by one day: the value at row d is the measure at the close of bar d-1
    m = {k: v.shift(1) for k, v in m.items()}
    mkt = {"5 market 3-day return": mk3.shift(1), "6 share of coins falling": falling.shift(1), "7 BTC 3-day return": btc3.shift(1)}
    return m, mkt


def strategy_frame(B, key, coin_m, mkt):
    """A strategy's days (held at the previous close or traded in the day) with its return and the 9 measures."""
    R, P = B.R[key], B.P[key]
    d = pd.DataFrame({"ret": R, "prev_pos": P}).dropna(subset=["ret"])
    d = d[(d.ret != 0) | (d.prev_pos != 0)].copy()
    day = d.index.get_level_values("day")
    coin = d.index.get_level_values("coin").str[:-3]
    for k, frame in coin_m.items():
        s = frame.stack(future_stack=True)
        s.index.names = ["day", "coin"]
        d[k] = s.reindex(pd.MultiIndex.from_arrays([day, coin])).to_numpy()
    for k, ser in mkt.items():
        d[k] = ser.reindex(day).to_numpy()
    # 8: the strategy's mean return per coin-day over its days in d-5..d-1 (all coins); none = 0
    per_day = d.groupby(level="day").ret.agg(["sum", "count"]).asfreq("D").fillna(0)
    roll = per_day.rolling(5, min_periods=1).sum().shift(1)
    m8 = (roll["sum"] / roll["count"].replace(0, np.nan)).fillna(0.0)
    d["8 strategy's last 5 days"] = m8.reindex(day).fillna(0.0).to_numpy()
    # 9: consecutive previous closes (to d-1) with a position of the same sign on the coin (calendar days)
    sign = np.sign(P).unstack("coin").asfreq("D")
    age = pd.DataFrame(0, index=sign.index, columns=sign.columns, dtype=float)
    prev_s, run = None, None
    for t in sign.index:
        s = sign.loc[t].fillna(0.0)
        run = (s != 0).astype(float) if prev_s is None else np.where((s != 0) & (s == prev_s), run + 1, (s != 0).astype(float))
        age.loc[t] = run
        prev_s = s
    a = age.stack(future_stack=True)
    d["9 position age"] = a.reindex(d.index).fillna(0.0).to_numpy()
    return d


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


def read_conditions(d, cut_worst):
    """Per condition and half: the condition's held share, mean return holds / not, difference and t, share of losing
    days and of worst-10 % days in each. Cutoffs on the first half."""
    first = d.index.get_level_values("day") < SPLIT
    rows, holds = [], {}
    for name, direction in CONDITIONS:
        v = d[name]
        q = v[first].quantile(0.8 if direction == "high" else 0.2)
        h = (v >= q) if direction == "high" else (v <= q)
        h = h & v.notna()
        holds[name] = h
        for half, sel in (("2016-21", first), ("2022-26", ~first)):
            y, x = d.ret[sel], h[sel]
            diff, t = clustered_diff(y, x, y.index.get_level_values("day"))
            rows.append({"condition": name, "direction": direction, "cutoff": float(q), "half": half,
                         "days": int(sel.sum()), "share_holds": round(float(x.mean()), 3),
                         "mean_holds_bps": round(float(y[x].mean() * 1e4), 2), "mean_not_bps": round(float(y[~x].mean() * 1e4), 2),
                         "difference_bps": round(diff * 1e4, 2), "t_clustered": round(t, 2),
                         "losing_share_holds": round(float((y[x] < 0).mean()), 3), "losing_share_not": round(float((y[~x] < 0).mean()), 3),
                         "worst10_share_holds": round(float((y[x] < cut_worst).mean()), 3), "worst10_share_not": round(float((y[~x] < cut_worst).mean()), 3),
                         "sum_holds": round(float(y[x].sum()), 4), "sum_not": round(float(y[~x].sum()), 4)})
    return pd.DataFrame(rows), holds


def main(account):
    B = Book(account)
    w0 = dict(B.weights)
    base = B.daily(w0)
    ref = pd.read_csv(DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    j = ref.index.intersection(base.index)
    res = {"portfolio": str(PORTFOLIO.relative_to(REPO)), "account": account, "scale": SCALE,
           "reproduces_expected_range": {"days": int(len(base)), "days_common": int(len(j)),
                                         "max_abs_difference": float((base[j] - ref[j]).abs().max())}}
    print(res["reproduces_expected_range"], flush=True)
    C = closes(B.coins)
    coin_m, mkt = market_measures(C)

    cond_rows, chosen, holds_all = [], {}, {}
    for tag, key in STRATS.items():
        d = strategy_frame(B, key, coin_m, mkt)
        cut = float(d.ret.quantile(0.10))
        tab, holds = read_conditions(d, cut)
        tab.insert(0, "strategy", f"{tag} {short(key)}")
        cond_rows.append(tab)
        f = tab[tab.half == "2016-21"]
        ok = f[(f.difference_bps < 0) & (f.t_clustered <= -2)].sort_values("t_clustered").head(2)
        chosen[tag] = list(ok.condition)
        holds_all[tag] = holds
        first = d.index.get_level_values("day") < SPLIT
        res[f"strategy {tag}"] = {"key": key, "days": int(len(d)), "days_2016_21": int(first.sum()), "days_2022_26": int((~first).sum()),
                                  "worst10_cutoff_bps": round(cut * 1e4, 1),
                                  "losing_share": round(float((d.ret < 0).mean()), 3),
                                  "mean_bps": {"2016-21": round(float(d.ret[first].mean() * 1e4), 2), "2022-26": round(float(d.ret[~first].mean() * 1e4), 2)},
                                  "chosen": chosen[tag],
                                  "carries_over": {c: bool(((s := tab[(tab.condition == c) & (tab.half == "2022-26")].iloc[0]).difference_bps < 0) and s.t_clustered <= -2)
                                                   for c in chosen[tag]}}
        print(tag, res[f"strategy {tag}"], flush=True)
    conds = pd.concat(cond_rows, ignore_index=True)

    # the portfolio, the chosen strategies' positions halved when a chosen condition holds
    def scale_for(tags):
        K = pd.DataFrame(1.0, index=B.R.index, columns=B.R.columns)
        for tag in tags:
            if not chosen[tag]:
                continue
            h = pd.concat([holds_all[tag][c] for c in chosen[tag]], axis=1).any(axis=1)
            K.loc[h[h].index, STRATS[tag]] = SCALE
        return K
    variants = {"no change": None, "A halved": scale_for(["A"]), "B halved": scale_for(["B"]), "A and B halved": scale_for(["A", "B"])}
    prow = []
    for name, K in variants.items():
        if K is not None and (K == 1).all().all():
            prow.append({"variant": name, "note": "no condition chosen: same as no change"})
            continue
        day = B.daily(w0, K)
        all_f = B.factors_fall(w0, K)
        row = {"variant": name}
        for span, s in (("all years", day), ("2016-21", day[day.index < SPLIT]), ("2022-26", day[day.index >= SPLIT])):
            for k, v in measures(s).items():
                row[f"{k} {span}"] = v
        row["worst fall at the factors, all years"] = all_f
        row["size it gives"] = round(0.40 / (2 * all_f), 4)
        row["worst fall at the factors, 2022-26"] = B.factors_fall(w0, K, SPLIT)
        if K is not None:
            row["share of the strategy's days scaled"] = {t: round(float((K[STRATS[t]] < 1)[B.R[STRATS[t]].notna() & ((B.R[STRATS[t]] != 0) | (B.P[STRATS[t]] != 0))].mean()), 3) for t in STRATS}
        prow.append(row)
        print(row, flush=True)
    res["portfolio_variants"] = prow
    conds.to_csv(HERE / "conditions.csv", index=False)
    pd.DataFrame(prow).to_csv(HERE / "portfolio.csv", index=False)
    (HERE / "result.json").write_text(json.dumps(res, indent=1, default=str) + "\n")


if __name__ == "__main__":
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--python")
    x = a.parse_args()
    main(x.account)
