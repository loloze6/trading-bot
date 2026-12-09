"""Worst falls (runs/WORST_FALLS_RUN.md): where the live portfolio's worst falls come from. Each day's portfolio
return (expected_range.py's arithmetic, after measured costs at the account) split exactly into one part per strategy
and coin; the 5 deepest falls and the down windows from 2022; each strategy's and coin's share of the loss against its
share of the positions; the conditions the losing positions were held in (the coin's regime and the market's at the
previous close, the side, |forecast|); leave-one-out on the 15 strategies (rule 5 on the 14 others, no other candidate).

    VENV_PYTHON worst_falls.py [--account 538]

Writes in this folder: result.json, falls_by_strategy.csv, falls_by_coin.csv, conditions.csv, forecast.csv, loo.csv.
Why this cannot leak: it reads finished records and closes after the fact; each condition is read at the previous
close (the regime rule uses closes up to that close; the forecast is the record's at that close); nothing here is read
by a strategy, and nothing is chosen.
"""
import argparse, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
for p in (REPO / "live_preparation/coin_choice/helper", STEPS / "common", STEPS / "orchestration/combine/helper",
          STEPS / "runs/market_regime_check"):
    sys.path.insert(0, str(p))
import pinned  # noqa: E402

PORTFOLIO = REPO / "trading-bot/portfolios/v8_24coins/portfolio.json"
DAILY = STEPS / "runs/stage5_mock/expected_range.daily.csv.gz"
PERIODS = STEPS / "orchestration/portfolio_analysis/v21/periods.csv"
WINDOWS = STEPS / "04_backtest/windows/research_2016.json"
BINS = [0, 5, 10, 15, 20.0001]
LABELS = ["0-5", "5-10", "10-15", "15-20"]


def short(k):
    """A strategy's code chain: 011-01_weekend-rise....b2_....b1_... -> 011-01.b2.b1."""
    parts = k.split("__", 1)[1].rsplit("_", 1)[0].split(".")
    return ".".join(p.split("_")[0] for p in parts)


# ---- the records, with the forecast at the previous close ----------------------------------------------------------
def book_days_fc(record, coins):
    """backtest.book_days, plus |forecast| at the previous close (the last bar of the previous day)."""
    import backtest as bt
    f = record / "chart_bars.csv.gz"
    if not f.exists():
        return None
    b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "close", "forecast", "position", "value"])
    b = b[b.coin.isin([c + "USD" for c in coins])]
    if b.empty:
        return None
    b["position"] = b.position.fillna(0.0)
    b["forecast"] = b.forecast.fillna(0.0)
    b = b.sort_values(["coin", "window", "timestamp"])
    g = b.groupby(["coin", "window"])
    b["turn"] = bt.traded(b.position, g.position.shift(1), g.close.pct_change(), g.value.pct_change())
    b["day"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    d = b.groupby(["coin", "window", "day"], as_index=False).agg(position=("position", "last"), forecast=("forecast", "last"),
                                                                 value=("value", "last"), turn=("turn", "sum"))
    g = d.groupby(["coin", "window"])
    d["ret"], d["prev_pos"], d["prev_fc"] = g.value.pct_change(), g.position.shift(1), g.forecast.shift(1)
    d = d.dropna(subset=["ret"]).drop_duplicates(["day", "coin"])
    return d[["day", "coin", "window", "ret", "prev_pos", "turn", "prev_fc"]]


def coin_days_fc(version, coin_list):
    """backtest.coin_days with book_days_fc (the same records, the same order of sources)."""
    import backtest as bt
    weights, rows = bt.version_books(version)
    parts = []
    for k in weights:
        seen = set()
        for rec, cs in bt.record_sources(rows[k]):
            want = [c for c in coin_list if c in cs and c not in seen]
            d = book_days_fc(rec, want) if want else None
            if d is not None:
                seen |= {c[:-3] for c in d.coin.unique()}
                parts.append(d.assign(book=k))
    return pd.concat(parts, ignore_index=True), weights, rows


# ---- the portfolio, split into parts -------------------------------------------------------------------------------
class Book:
    def __init__(self, account):
        import backtest as bt
        import coin_choice
        p = json.loads(PORTFOLIO.read_text())
        self.coins = [c[:-3] for c in p["coins"]]
        venue = coin_choice.venue_table(STEPS / "runs/coin_choice_replay")
        cd, self.weights, self.rows = coin_days_fc(p["research_version"], self.coins)
        cd = cd[cd.coin.isin([c + "USD" for c in self.coins])]
        self.R = cd.pivot_table(index=["day", "coin"], columns="book", values="ret")
        ix = self.R.index
        self.P = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_pos").reindex(ix).fillna(0)
        self.T = cd.pivot_table(index=["day", "coin"], columns="book", values="turn").reindex(ix).fillna(0)
        self.F = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_fc").reindex(ix).fillna(0)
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

    def parts(self, w):
        """Per (day, coin) row and strategy: its part of the day's portfolio return after measured costs (the parts
        of a day sum to the day's return), and its allocation (weight x previous-close position x multiplier)."""
        import backtest as bt
        w = pd.Series(w).reindex(self.R.columns).fillna(0.0)
        have = self.R.notna()
        m = self.m[:, None]
        Rw = self.R.fillna(0.0) * w * m
        Tw = (self.T * w).where(have, 0.0) * m
        Aw = (self.P * w).where(have, 0.0) * m
        keep = (have & (w > 0)).any(axis=1)                       # net's min_count=1 on the books held
        gross_b = Rw + Tw * self.engine[:, None]
        turn = Tw.sum(axis=1)
        alloc = Aw.sum(axis=1)
        u, ratio = bt.units(alloc, self.money, self.unit)
        held = alloc.abs() > 1e-12
        notional = (alloc.abs() * self.money)[held].groupby(self.coin[held.to_numpy()]).median()
        size = {c: bt.order_size(notional.get(c, 0)) for c in set(self.coin)}
        meas = np.array([self.venue[c]["fee"] + 0.5 * self.venue[c]["spread"] + self.venue[c][f"slip{size[c]}"] for c in self.coin])
        part = gross_b.mul(ratio, axis=0) - Tw.mul(ratio.abs() * meas, axis=0)
        part, Aw = part[keep], Aw[keep]
        n = part.groupby(level="day").size()
        nd = n.reindex(part.index.get_level_values("day")).to_numpy()[:, None]
        return part / nd, Aw / nd       # a share of the portfolio's day

    def daily(self, w):
        part, _ = self.parts(w)
        return part.sum(axis=1).groupby(level="day").sum()


def measures(day):
    eq = (1 + day).cumprod()
    yearly = float(eq.iloc[-1] ** (365 / len(day)) - 1)
    wf = float((1 - eq / eq.cummax()).max())
    return {"yearly": round(yearly, 4), "worst_fall": round(wf, 4), "calmar": round(yearly / wf, 3),
            "sharpe": round(float(day.mean() / day.std() * math.sqrt(365)), 3)}


# ---- conditions ----------------------------------------------------------------------------------------------------
def coin_regime_prev(index):
    import boxes as bx
    out = pd.Series(None, index=index, dtype=object)
    day = index.get_level_values("day")
    coin = index.get_level_values("coin")
    for c in sorted(set(coin)):
        sel = np.asarray(coin == c)
        prev = pd.DatetimeIndex(day[sel]) - pd.Timedelta("1D")
        out[sel] = bx.daily_regimes(c, prev)
    return out.fillna("unknown")


def market_regime_prev():
    import market_regime_check as mrc
    import regime
    idx, _, _, _ = mrc.market()
    return regime.coin_regime(idx)["regime"].shift(1).fillna("unknown")


def episodes(day):
    import market_regime_check as mrc
    out = []
    for i, (p, t, depth) in enumerate(mrc.falls(day), 1):
        days = day.loc[p:t].index[1:]
        out.append({"name": f"fall {i}", "kind": "deepest fall", "start": days[0], "end": t, "depth": depth})
    per = pd.read_csv(PERIODS)
    win = json.loads(WINDOWS.read_text())
    for _, r in per.iterrows():
        wdw = win[int(r.window) - 1]["test"]
        if int(r.year) >= 2022 and r.holding_return < 0:
            s, e = pd.Timestamp(wdw["start"]), pd.Timestamp(wdw["end"])
            seg = day.loc[s:e]
            eq = (1 + seg).cumprod()
            out.append({"name": f"window {int(r.window)} ({wdw['start'][:7]})", "kind": "down window from 2022",
                        "start": s, "end": e, "depth": float((1 - eq / eq.cummax().clip(lower=1)).max()),
                        "holding_return": float(r.holding_return)})
    return out


def top_share(loss_by, k):
    """The k largest losers' losses / all losers' losses (gross)."""
    los = -loss_by[loss_by < 0].sort_values()
    return float(los.iloc[:k].sum() / los.sum()) if los.sum() > 0 else float("nan"), list(los.index[:k])


def main(account):
    B = Book(account)
    w0 = dict(B.weights)
    part, alloc = B.parts(w0)
    day = part.sum(axis=1).groupby(level="day").sum()
    ref = pd.read_csv(DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    j = ref.index.intersection(day.index)
    check = {"days_here": int(len(day)), "days_reference": int(len(ref)), "days_common": int(len(j)),
             "max_abs_difference": float((day[j] - ref[j]).abs().max())}
    print("reproduction:", check, flush=True)
    res = {"portfolio": str(PORTFOLIO.relative_to(REPO)), "account": account, "reproduces_expected_range": check,
           "whole_span": {"first_day": str(day.index.min().date()), "last_day": str(day.index.max().date()), **measures(day)}}

    # conditions per (day, coin) row and strategy
    ix = part.index
    creg = coin_regime_prev(ix).to_numpy()
    mreg = market_regime_prev()
    mreg_row = mreg.reindex(ix.get_level_values("day")).fillna("unknown").to_numpy()
    long_ = (B.P.loc[ix] > 0).to_numpy(); short_ = (B.P.loc[ix] < 0).to_numpy()
    fc = B.F.loc[ix].abs().to_numpy()
    fcbin = np.asarray(pd.cut(fc.ravel(), BINS, labels=LABELS, right=False).astype(str)).reshape(fc.shape)
    books = list(part.columns)
    longform = pd.DataFrame({
        "day": np.repeat(ix.get_level_values("day"), len(books)),
        "coin": np.repeat(ix.get_level_values("coin").str[:-3], len(books)),
        "book": np.tile([short(b) for b in books], len(ix)),
        "part": part.to_numpy().ravel(), "pos": alloc.abs().to_numpy().ravel(),
        "coin_regime": np.repeat(creg, len(books)), "market_regime": np.repeat(mreg_row, len(books)),
        "side": np.where(long_, "long", np.where(short_, "short", "flat")).ravel(), "fc_bin": fcbin.ravel()})
    longform = longform[(longform.pos > 0) | (longform.part != 0)]
    held = longform[longform.side != "flat"]

    eps = episodes(day)
    rows_s, rows_c, rows_cond = [], [], []
    summ = []
    for e in eps:
        sel = (held.day >= e["start"]) & (held.day <= e["end"])
        h = held[sel]
        net = float(h.part.sum())
        comp = float((1 + day.loc[e["start"]:e["end"]]).prod() - 1)
        by_s, pos_s = h.groupby("book").part.sum(), h.groupby("book").pos.sum()
        by_c, pos_c = h.groupby("coin").part.sum(), h.groupby("coin").pos.sum()
        ts, top_s = top_share(by_s, 4); tc, top_c = top_share(by_c, 6)
        pos_top_s = float(pos_s[top_s].sum() / pos_s.sum()); pos_top_c = float(pos_c[top_c].sum() / pos_c.sum())
        gross = float(-by_s[by_s < 0].sum())
        for b in by_s.index:
            rows_s.append({"episode": e["name"], "book": b, "part": round(by_s[b], 5), "share_of_net_loss": round(by_s[b] / net, 3) if net else None,
                           "share_of_gross_losses": round(-by_s[b] / gross, 3) if by_s[b] < 0 else 0.0,
                           "share_of_positions": round(pos_s[b] / pos_s.sum(), 3)})
        for c in by_c.index:
            rows_c.append({"episode": e["name"], "coin": c, "part": round(by_c[c], 5),
                           "share_of_gross_losses": round(-by_c[c] / float(-by_c[by_c < 0].sum()), 3) if by_c[c] < 0 else 0.0,
                           "share_of_positions": round(pos_c[c] / pos_c.sum(), 3)})
        cond = {}
        for key in ("coin_regime", "market_regime", "side", "fc_bin"):
            g = h.groupby(key)
            lossg = g.part.apply(lambda s: -s[s < 0].sum())
            for v in g.groups:
                rows_cond.append({"episode": e["name"], "condition": key, "value": v,
                                  "part": round(float(g.part.sum()[v]), 5),
                                  "share_of_gross_losses": round(float(lossg[v] / lossg.sum()), 3) if lossg.sum() > 0 else None,
                                  "share_of_positions": round(float(g.pos.sum()[v] / h.pos.sum()), 3)})
            cond[key] = (h.groupby(key).part.sum() / net).round(3).sort_values(ascending=False).to_dict() if net else {}
        summ.append({"name": e["name"], "kind": e["kind"], "start": str(e["start"].date()), "end": str(e["end"].date()),
                     "depth": round(e["depth"], 4), "compounded": round(comp, 4), "sum_of_parts": round(net, 4),
                     **({"holding_return": round(e["holding_return"], 4)} if "holding_return" in e else {}),
                     "strategies_losing": int((by_s < 0).sum()),
                     "top4_strategies": top_s, "top4_share_of_gross_losses": round(ts, 3), "top4_share_of_positions": round(pos_top_s, 3),
                     "top6_coins": top_c, "top6_coins_share_of_gross_losses": round(tc, 3), "top6_coins_share_of_positions": round(pos_top_c, 3),
                     "share_of_net_loss_by": cond})
    res["episodes"] = summ

    # base rates over all days: each condition's share of the positions; return per unit of position
    base = {}
    for key in ("coin_regime", "market_regime", "side", "fc_bin", "book"):
        g = held.groupby(key)
        base[key] = {"share_of_positions": (g.pos.sum() / held.pos.sum()).round(3).to_dict()}
    res["all_days"] = base
    # forecast: return per unit of position, by |forecast| bin, in the deepest falls, the down windows, all days
    fall_mask = pd.Series(False, index=held.index); win_mask = pd.Series(False, index=held.index)
    for e in eps:
        m_ = (held.day >= e["start"]) & (held.day <= e["end"])
        if e["kind"] == "deepest fall":
            fall_mask |= m_
        else:
            win_mask |= m_
    fcrows = []
    for name, msk in (("deepest falls", fall_mask), ("down windows from 2022", win_mask), ("all days", pd.Series(True, index=held.index)),
                      ("all other days", ~(fall_mask | win_mask))):
        h = held[msk]
        for (side, b), g in h.groupby(["side", "fc_bin"]):
            fcrows.append({"days": name, "side": side, "fc_bin": b, "part": round(float(g.part.sum()), 5),
                           "position": round(float(g.pos.sum()), 3), "return_per_unit_position_bps": round(float(g.part.sum() / g.pos.sum() * 1e4), 2),
                           "share_of_positions": round(float(g.pos.sum() / h.pos.sum()), 3)})
    # leave-one-out: rule 5 on the 14 others, no other candidate
    import combine as cb, update as up, sizing as sz
    keys = list(w0)
    C = up.cells(B.rows, keys)
    def rule5(ks):
        known = C[C.key.isin(set(ks)) & C.regime.notna()]
        w, _, _, _ = cb.choose([B.rows[k] for k in ks], known, related=lambda a, b, r: False)
        return w
    wcheck = rule5(keys)
    res["rule5_rebuild_matches"] = bool(set(wcheck) == set(w0) and all(abs(wcheck[k] - w0[k]) < 1e-3 for k in w0))
    coins24 = [c + "USD" for c in B.coins]
    import coins as coin_rules
    common = [c + "USD" for c in coin_rules.portfolio_group()]
    def fac(w):
        """The worst fall at the factors as the file's sizing_source measured it (sizing.for_version: the common
        records only, so the 5 final coins are left out)."""
        on = B.R.index.get_level_values("coin").isin(common)
        R, P = B.R[on], B.P[on]
        ww = pd.Series(w).reindex(R.columns).fillna(0.0)
        return sz.factors(R[R.columns[ww > 0]], P[R.columns[ww > 0]], ww[ww > 0], coins24)["worst_fall_at_the_factors"]
    loo = []
    f0 = fac(w0)
    loo.append({"removed": "(none: the live portfolio)", "books": len(w0), **measures(day), "worst_fall_at_the_factors": f0,
                "size_it_gives": round(0.40 / (2 * f0), 4)})
    for k in keys:
        w = rule5([x for x in keys if x != k])
        d = B.daily(w)
        f = fac(w)
        loo.append({"removed": short(k), "weight_removed": round(w0[k], 4), "books": len(w), **measures(d),
                    "worst_fall_at_the_factors": f, "size_it_gives": round(0.40 / (2 * f), 4)})
        print("loo", short(k), loo[-1], flush=True)
    res["leave_one_out_note"] = "file multipliers held fixed for yearly, worst fall, Calmar; worst fall at the factors recomputed on the 14 as the file's sizing_source (common records, 19 coins; the live file: 0.2138)"

    # the fall that sets the size: the worst fall at the factors as the file's sizing_source measured it
    import market_regime_check as mrc
    vp = json.loads((cb.FUNC / "portfolios" / "v8" / "portfolio.json").read_text())
    Rv, Pv, wv = sz.frames({b["key"]: b["weight"] for b in vp["books"]}, B.rows)
    live = json.loads(PORTFOLIO.read_text())["coins"]
    fv = sz.factors(Rv, Pv, wv, live)
    rv = (Rv * wv).sum(axis=1, min_count=1).dropna()
    rv = rv[rv.index.get_level_values("coin").isin(live)]
    dv = (rv * pd.Series(fv["coin_factor"]).reindex(rv.index.get_level_values("coin")).to_numpy()).groupby(level="day").mean() * fv["correlation_factor"]
    res["falls_at_the_factors"] = [{"peak": str(p_.date()), "trough": str(t_.date()), "depth": round(d_, 4)} for p_, t_, d_ in mrc.falls(dv, 3)]

    pd.DataFrame(rows_s).to_csv(HERE / "falls_by_strategy.csv", index=False)
    pd.DataFrame(rows_c).to_csv(HERE / "falls_by_coin.csv", index=False)
    pd.DataFrame(rows_cond).to_csv(HERE / "conditions.csv", index=False)
    pd.DataFrame(fcrows).to_csv(HERE / "forecast.csv", index=False)
    pd.DataFrame(loo).to_csv(HERE / "loo.csv", index=False)
    (HERE / "result.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    return res


if __name__ == "__main__":
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--python")
    x = a.parse_args()
    main(x.account)
