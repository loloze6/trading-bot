"""Replay, part `sizing` (card: ../../card.md; definition: common/replay.md; the factors: common/sizing.md): the coin
factors and the correlation factor measured again on another window, side by side with today's, and the portfolio
they give, in the judge's frame.

What runs again: the step's own functions, called as they are: `orchestration/combine/helper/sizing.py`'s `frames`
(the version's books on the common records) and `factors` (coin factors, correlation factor). The setting only
filters `factors`' inputs to the window's days; the step is not edited.

The setting (`SETTINGS`, the only names allowed): {"from": day, "to": day} (the window the factors are measured on;
every window the band reads must lie inside `chosen_on`, else refused). The factors are measured once on a fixed
window, as `sizing.factors` measures them: a window rolled forward is not a setting of the step's functions. For the
band (a length: 2/3, 1 and 3/2), the spec adds "days" (the window's length, to - from + 1) and "band_on": "days": a
value N of the band is the window of the N days ending on `to`.
Today: the same functions on the whole history (no filter), as `sizing.for_version` measured the live file; the check
compares them with the live file's `coin_scaling` and `sizing_source`.
A decision: one per coin ({"strategy": the coin, "today": its factor, "replayed": its factor}) and one for the
correlation factor ({"strategy": "correlation_factor", ...}).

`evaluate` (called by replay.py's `judge_rows`): the Book at the new factors (`portfolio_book.Book.at_factors`), in the
judge's frame (the size follows the new worst fall at the factors, measured at the new factors on the whole history),
and the deepest fall at that size, coin by coin: each coin's share of its losses and of its gross positions.

Why this cannot leak: the factors read only volatilities of finished records on the window's days, never whether a
strategy or a coin earned; the window ends on `to` and the judge part starts the day after it (replay.py,
`judge_from`). The coin split of the deepest fall is a reading of the result, it decides nothing.
"""
import copy, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

STEPS = Path(__file__).resolve().parents[4]
for _p in (STEPS / "common", STEPS / "orchestration" / "combine" / "helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))


SETTINGS = {
    "from": "the first day of the window the coin and correlation factors are measured on; a day YYYY-MM-DD; its kind: none",
    "to": "the last day of that window; a day YYYY-MM-DD; its kind: none",
    "days": "the window's length (to - from + 1), for the band: a value N is the N days ending on `to`; days; its kind: length",
}


def check_spec(spec, settings):
    """The setting's names are the part's (SETTINGS), and every window the band reads lies inside `chosen_on`."""
    bad = sorted(set(spec["setting"]) - set(SETTINGS))
    if bad:
        raise SystemExit(f"replay sizing: unknown setting {bad}; the allowed names: {', '.join(SETTINGS)}")
    lo, hi = (pd.Timestamp(d) for d in spec["chosen_on"])
    for s in settings:
        frm, to = window(spec["setting"], s)
        if frm < lo or to > hi:
            raise SystemExit(f"replay sizing: the window {frm.date()} to {to.date()} (setting {s}) is not inside chosen_on {spec['chosen_on']}")


def inputs(spec):
    """The portfolio file, and the step's inputs: its version's books on the common records (`sizing.frames`)."""
    import combine as cb
    import portfolio_book as pb
    import sizing as sz
    f = json.loads(Path(spec.get("portfolio") or pb.LIVE).read_text())
    v = json.loads((cb.FUNC / "portfolios" / f["research_version"] / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    R, P, w = sz.frames({b["key"]: b["weight"] for b in v["books"]}, rows)
    return f, R, P, w


def window(setting, s):
    """The window (first day, last day) of the setting; s: a value of the band (N days ending on `to`) or None."""
    to = pd.Timestamp(setting["to"])
    frm = pd.Timestamp(setting["from"]) if s is None else to - pd.Timedelta(days=int(s) - 1)
    if s is None and "days" in setting and int(setting["days"]) != (to - frm).days + 1:
        raise SystemExit(f"replay sizing: days {setting['days']} is not the window's length {(to - frm).days + 1}")
    return frm, to


def measured(R, P, w, coins, frm=None, to=None):
    """`sizing.factors` on the days of [frm, to] (all days when None)."""
    import sizing as sz
    if frm is not None:
        d = R.index.get_level_values("day")
        on = (d >= frm) & (d <= to)
        R, P = R[on], P[on]
    return sz.factors(R, P, w, coins)


def same(a, b):
    """The coin factors, the default and the correlation factor of two measures equal (and where they differ)."""
    diff = {c: [a["coin_factor"][c], b["coin_factor"].get(c)] for c in a["coin_factor"] if a["coin_factor"][c] != b["coin_factor"].get(c)}
    for k in ("default_coin_factor", "correlation_factor"):
        if a[k] != b[k]:
            diff[k] = [a[k], b[k]]
    return diff


def replay(spec, settings):
    check_spec(spec, settings)
    f, R, P, w = inputs(spec)
    coins = f["coins"]
    today = measured(R, P, w, coins)
    cs = f["coin_scaling"]
    live = {"coin_factor": cs["coin_scalar"], "default_coin_factor": cs["default_scalar"], "correlation_factor": cs["correlation_factor"]}
    days = R.index.get_level_values("day")
    first, last = days.min(), days.max()
    diff = same(today, live)
    fall_ok = today["worst_fall_at_the_factors"] == f["sizing_source"]["worst_fall_at_the_factors"]
    check = {"today_reproduced": not diff and fall_ok,
             "today_window": [str(first.date()), str(last.date())],
             "differences_from_the_file": diff,
             "worst_fall_at_the_factors": [today["worst_fall_at_the_factors"], f["sizing_source"]["worst_fall_at_the_factors"]],
             "the_filter_at_today_s_window_is_neutral": not same(today, measured(R, P, w, coins, first, last))}
    by_setting = {}
    for s in settings:
        frm, to = window(spec["setting"], s)
        rep = measured(R, P, w, coins, frm, to)
        dec = [{"strategy": c, "today": today["coin_factor"][c], "replayed": rep["coin_factor"][c]} for c in coins]
        dec.append({"strategy": "correlation_factor", "today": today["correlation_factor"], "replayed": rep["correlation_factor"]})
        by_setting[str(s)] = {"window": [str(frm.date()), str(to.date())], "decisions": dec,
                              "coin_factors": rep["coin_factor"], "correlation_factor": rep["correlation_factor"],
                              "default_coin_factor": rep["default_coin_factor"], "coins_without_record": rep["coins_without_record"],
                              "days_measured": rep["days"]}
    return {"inputs": "built from", "check": check, "by_setting": by_setting}


# ---- the frame's evaluation of a portfolio with new factors ---------------------------------------------------------
def fall_by_coin(B, w, pb):
    """The deepest fall of the book's daily return, and each coin's share of its losses (the coin's part of the daily
    return, the Book's own `daily` with only that coin's rows, summed over the fall's days, / the portfolio's) and of
    its gross positions (the coin's |position| at the previous close, summed over the strategies, x its multiplier,
    summed over the fall's days, / all coins')."""
    day = B.daily(w)
    f1 = pb.falls(day, 1)[0]
    peak, trough = pd.Timestamp(f1["peak"]), pd.Timestamp(f1["trough"])
    sel = (day.index > peak) & (day.index <= trough)
    coin = pd.Series(B.coin, index=B.R.index)
    parts = {}
    for c in B.coins:
        K = pd.DataFrame(np.repeat((coin == c).to_numpy(float)[:, None], B.R.shape[1], axis=1), index=B.R.index, columns=B.R.columns)
        parts[c] = B.daily(w, K).reindex(day.index).fillna(0.0)
    gap = float((pd.DataFrame(parts).sum(axis=1) - day).abs().max())
    total = float(day[sel].sum())
    ww = pd.Series(w).reindex(B.R.columns).fillna(0.0)
    pos = ((B.P * ww).where(B.R.notna(), 0.0).sum(axis=1) * B.m).abs()
    d = pos.index.get_level_values("day")
    pos = pos[(d > peak) & (d <= trough)].groupby(B.coin[((d > peak) & (d <= trough))]).sum()
    return {**f1, "sum_of_daily_returns": round(total, 6), "split_gap": gap,
            "loss_share": {c: round(float(parts[c][sel].sum()) / total, 4) for c in B.coins},
            "position_share": {c: round(float(pos.get(c, 0.0) / pos.sum()), 4) for c in B.coins}}


def evaluate(B, p, w, split):
    """One setting's portfolio in the judge's frame (`judge.evaluate` on the Book at the new factors), and the deepest
    fall at its accepted size, coin by coin."""
    import judge as jg
    import portfolio_book as pb
    Bs = B.at_factors(p["coin_factors"], p["correlation_factor"])
    row = jg.evaluate(Bs, w, None, pb, split)
    Ba = copy.copy(Bs)
    Ba.m = Bs.m * (pb.ACCEPTED / (2 * row["factors_fall"]) / B.file["size"])
    return {**row, "fall_1_at_the_accepted_size": fall_by_coin(Ba, w, pb),
            "coin_factors": p["coin_factors"], "correlation_factor": p["correlation_factor"]}
