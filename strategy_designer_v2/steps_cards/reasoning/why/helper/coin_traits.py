"""coin_traits: the why's "on which coins" level (card: ../card.md; the operator, 2026-12-16: "Side and currency are
complementary (it could be a loss on long against coins that are xxx and yyy)").

Does the position's loss in the costly moves sit more on coins with certain characteristics? A fixed list of
characteristics, each read at the previous close from the coin's own daily bars, each splitting the coin-days into
fixed groups (above / below the median of the frame's coin-days; the market type by its own names). For each: the
position's points (position x the coin's move: the side held and the coins chosen together, the two complementary
position terms) by group, adding up to the total; each group's share of the exposure; its points per unit held; and
Welch's t on the loss per unit of risk (the move against the coin's usual move, on the side held), coin-day by
coin-day (|t| >= 2: "tells apart", common/verdicts.md).

Why this cannot leak: every characteristic of a coin-day is computed from daily closes and volumes up to the previous
close (rolling windows shifted by one day); the market type is the regime contract's daily state at the previous close.
"""
import numpy as np
import pandas as pd

import decisions as D

DATA = D.ROOT / "trading-bot" / "local_data"
TRAITS = {
    "its usual swing": ("swing", "more volatile", "calmer"),
    "continuation of its moves": ("continuation", "trending (moves continue)", "reverting (moves reverse)"),
    "its traded volume": ("volume", "more traded", "less traded"),
    "its time since listing": ("age", "older", "younger"),
    "how closely it follows the market": ("follow", "following the market", "moving on its own"),
}


def daily_bars(coin):
    """The coin's daily bars, or None when it has no daily file (its characteristics are then 'not known yet')."""
    if not (DATA / f"kraken_{coin}USD_1d.csv").exists():
        return None
    d = pd.read_csv(DATA / f"kraken_{coin}USD_1d.csv", usecols=["timestamp", "close", "quote_asset_volume"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    return d.drop_duplicates("day").set_index("day").sort_index()


def traits(coins):
    """Per (day, coin): each characteristic as known at the previous close (the value used on `day`)."""
    bars = {c: b for c in coins if (b := daily_bars(c)) is not None}
    if not bars:
        return pd.DataFrame(columns=["day", "coin", "swing", "continuation", "volume", "age", "follow"])
    ret = pd.DataFrame({c: b.close.pct_change() for c, b in bars.items()})
    market = ret.mean(axis=1)
    out = []
    for c, b in bars.items():
        r = ret[c]
        first = b.index[b.quote_asset_volume.fillna(0) > 0].min()
        t = pd.DataFrame({
            "swing": r.rolling(30, min_periods=20).std(),
            "continuation": r.rolling(60, min_periods=40).apply(lambda s: s.autocorr(1), raw=False),
            "volume": b.quote_asset_volume.reindex(r.index).rolling(30, min_periods=20).mean(),
            "age": pd.Series((r.index - first).days, index=r.index, dtype=float),
            "follow": r.rolling(60, min_periods=40).corr(market),
        }).shift(1)                                                     # known at the previous close
        t["coin"] = c
        out.append(t.rename_axis("day").reset_index())
    return pd.concat(out, ignore_index=True)


def with_traits(x):
    t = traits(sorted(x.coin.unique()))
    t["day"] = pd.to_datetime(t["day"])
    out = x.merge(t, on=["day", "coin"], how="left")
    return out if "box_regime" in out else out.assign(box_regime=market_types(out))


def market_types(x):
    """Each coin-day's market type at the previous close: the regime contract's daily state
    (`orchestration/combine/helper/boxes.daily_regimes`, the portfolio's boxes); None when not known."""
    import sys
    sys.path.insert(0, str(D.STEPS / "orchestration" / "combine" / "helper"))
    import boxes
    reg = {}
    for c in x.coin.unique():
        if not (DATA / f"kraken_{c}USD_1d.csv").exists():
            continue
        days = sorted(x.loc[x.coin == c, "day"].unique())
        prev = [pd.Timestamp(d) - pd.Timedelta(days=1) for d in days]
        reg.update({(c, pd.Timestamp(d)): r for d, r in zip(days, boxes.daily_regimes(c + "USD", prev))})
    return [reg.get((c, pd.Timestamp(d))) for c, d in zip(x.coin, x.day)]


def thresholds(x):
    """The cut of each characteristic: the median of the frame's coin-days (recorded, so that another reader, the
    judge, groups other coin-days the same way)."""
    u = x.drop_duplicates(["day", "coin"])
    return {col: float(u[col].median()) for col, _, _ in TRAITS.values() if col in u}


def with_groups(x):
    """Each coin-day's group for every characteristic, fixed once on the whole frame (the median of all its coin-days),
    so that a subset (the falls, a half) keeps the same groups."""
    cols = {f"cg:{col}": groups_of(x, col, (hi, lo)) for col, hi, lo in TRAITS.values()}
    cols["cg:box_regime"] = groups_of(x, "box_regime", (None, None))
    return x.assign(**cols)


def group_of_value(col, value, cut):
    """One coin-day's group from its characteristic's value and the recorded cut (the judge's reading)."""
    names = next((hi, lo) for c, hi, lo in TRAITS.values() if c == col)
    if value is None or value != value:
        return "not known yet"
    return names[0] if value > cut else names[1]


def groups_of(x, col, names):
    """Fixed groups: above / below the median of the frame's coin-days (the median is a rule fixed before any result);
    the market type by its own names; no value: 'not known yet'."""
    if col == "box_regime":
        return x[col].fillna("unknown")
    med = x.drop_duplicates(["day", "coin"])[col].median()
    return pd.Series(np.where(x[col].isna(), "not known yet", np.where(x[col] > med, names[0], names[1])), index=x.index)


def split(x, cases, col, names):
    """The position's points in the cases, by group: points, share of the exposure, points per unit held, and Welch's
    t of the loss per unit held (each group against all the others), coin-day by coin-day."""
    d = x[cases]
    g = d[f"cg:{col}"] if f"cg:{col}" in d else groups_of(d, col, names)
    r = d.scale * d.pos * d.move
    e = (d.scale * d.pos).abs()
    held = e > 1e-12
    # the loss per unit of risk: the coin's move against its usual size, on the side held (the bot sizes positions by
    # volatility, so a loss per unit of exposure would always be larger on volatile coins: arithmetic, not a finding)
    per = np.sign(d.pos[held]) * d.move_vs_usual[held]
    tot_e = float(e.sum())
    rows = []
    for name in sorted(g.unique()):
        m = (g == name)
        a, b = per[m[held]], per[~m[held]]
        se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)) if len(a) > 1 and len(b) > 1 else np.nan
        rows.append({"group": name, "points": round(100 * float(r[m].sum()), 1),
                     "share of the exposure": round(float(e[m].sum()) / tot_e, 3) if tot_e else None,
                     "points per unit held": round(float(r[m].sum()) / float(e[m].sum()), 4) if float(e[m].sum()) else None,
                     "loss per unit of risk": round(float(a.mean()), 3) if len(a) else None,
                     "t": round(float((a.mean() - b.mean()) / se), 1) if se and se > 0 else None,
                     "coin-days held": int(len(a))})
    return sorted(rows, key=lambda r: r["points"])


def level(x, cases):
    """Every characteristic's split (nothing filtered) and the ones that tell apart: a group losing more per unit
    held than the others (t <= -2), ordered by |t|."""
    out, found = {}, []
    for label, (col, hi, lo) in list(TRAITS.items()) + [("its market type", ("box_regime", None, None))]:
        rows = split(x, cases, col, (hi, lo))
        out[label] = rows
        for r in rows:
            if r["group"] not in ("not known yet", "unknown") and r["t"] is not None and r["t"] <= -2:
                found.append({"characteristic": label, "column": col, "group": r["group"], **{k: r[k] for k in
                              ("points", "share of the exposure", "points per unit held", "loss per unit of risk", "t")}})
    found.sort(key=lambda f: f["t"])
    return out, found


def in_group(x, f):
    """The coin-days of a found group."""
    return x[f"cg:{f['column']}"] == f["group"]


def robust(x, cases, fdays, halves):
    """The characteristics that tell apart in the cases and also in the falls that set the size and in each half (the
    why's rules 8 and 9), ordered by |t|; with the full split of every characteristic (nothing filtered)."""
    table, found = level(x, cases)
    keys = lambda fs: {(f["characteristic"], f["group"]) for f in fs}
    keep = keys(level(x, cases & x.day.isin(fdays))[1])
    for a, b in halves:
        keep &= keys(level(x, cases & (x.day >= a) & (x.day <= b))[1])
    return table, found, [f for f in found if (f["characteristic"], f["group"]) in keep]


def phrase(f):
    """A found group in words: "coins moving on their own", "coins in rising agitated markets"."""
    if f["column"] == "box_regime":
        return f"coins in {f['group']} markets"
    g = f["group"].split(" (")[0].replace(" its ", " their ")
    return f"{g} coins" if g in ("more volatile", "calmer", "more traded", "less traded", "older", "younger", "trending", "reverting") else f"coins {g}"
