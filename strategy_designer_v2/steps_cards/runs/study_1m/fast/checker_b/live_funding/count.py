"""Checker B: v8's and v28's funding at live size, Kraken's own rates against the file's (PLAN.md).   VENV_PYTHON -W ignore count.py
Why this can't leak: finished positions to 2026-08-31, a payment priced on its own day; nothing is chosen."""
import sys, warnings; from rates import *
P = {p: json.loads((R / f"trading-bot/portfolios/{p}_24coins/portfolio.json").read_text()) for p in ("v8", "v28")}      # read only
DAYS = pd.date_range("2022-01-01", "2026-08-31"); K, F, B, first = {}, {}, {}, {}; YR = pd.Series(DAYS.year, DAYS)
for c in COINS:
    f = file(c); F[c] = (f * hours(f)).resample("D").sum().reindex(DAYS); o = own(c); first[c] = o.index[0]; k = o.resample("D").sum().reindex(DAYS); k[:o.index[0].normalize()] = np.nan; K[c] = k; b2 = own(c, False).resample("D").sum().reindex(DAYS); b2[:o.index[0].normalize()] = np.nan; B[c] = b2
F, K, B = pd.DataFrame(F), pd.DataFrame(K), pd.DataFrame(B); print("first Kraken rate after June 2022:", {c: str(d.date()) for c, d in first.items() if d > pd.Timestamp("2022-06-01")}); print("days without a rate: file", F.isna().sum()[lambda s: s > 0].to_dict(), "| Kraken after its first", {c: int(K[c][first[c]:].iloc[1:].isna().sum()) for c in COINS if K[c][first[c]:].iloc[1:].isna().any()}); M = K.isna() ; KF = K.fillna(F); BF = B.fillna(F); F0 = F
print("mean rate a year over the 24 coins, %, file and Kraken:", {int(y): (round(36500 * F[YR == y].stack().mean(), 1), round(36500 * KF[YR == y].stack().mean(), 1)) for y in range(2022, 2027)})
def points(h, rate): return -(h * rate.reindex(h.index)).fillna(0) / 24
def table(h, name):
    y = h.index.year; n = pd.Series(1, h.index).groupby(y).sum() / 365; n = n.where(n < .99, 1); out = {}
    for side, q in (("longs", h.clip(lower=0)), ("shorts", h.clip(upper=0)), ("all", h)):
        a, b, b2 = (100 * points(q, x).sum(axis=1).groupby(y).sum() / n for x in (F0, KF, BF)); out |= {(side, "held %"): 100 * q.sum(axis=1).groupby(y).mean() / 24, (side, "file"): a, (side, "Kraken"): b, (side, "change"): b - a}
        if side == "all": out[("all", "change, per row")] = b2 - a
    t = pd.DataFrame(out).round(2); print(f"\n## {name}, points of the account a year (+ received)"); print(t.to_string()); d = 100 * (points(h, KF) - points(h, F0)); print("all the days: change a year %.3f (longs %.3f, shorts %.3f)" % tuple(d_.sum(axis=1).sum() / (len(h) / 365) for d_ in (d, 100 * (points(h.clip(lower=0), KF) - points(h.clip(lower=0), F0)), 100 * (points(h.clip(upper=0), KF) - points(h.clip(upper=0), F0)))), "| per-row reading %.3f" % (100 * (points(h, BF) - points(h, F0)).sum().sum() / (len(h) / 365)), "| largest coins", (d.sum() / (len(h) / 365)).sort_values().round(3).iloc[[0, 1, 2, -2, -1]].to_dict()); return d
T = pd.read_csv("/root/d/two/two_positions.csv.gz"); T = T[T.coin.replace({"1000SHIB": "SHIB"}).isin(COINS)]; J = pd.read_csv("/root/d/two/two_positions_strategies.csv").set_index("strategy") if False else None
for p, d in P.items():
    cs = d["coin_scaling"]; x = pd.read_csv(f"/root/d/two/days_{p}.csv.gz", parse_dates=["day"]); x["coin"] = x.coin.replace({"1000SHIB": "SHIB"}); x = x[x.coin.isin(COINS)]; live = {c: cs["coin_scalar"][c + "USD"] / cs["default_scalar"] * cs["correlation_factor"] for c in COINS}
    x["k"] = x.coin.map(live); piv = lambda v: (x[v] * x.k).groupby([x.day, x.coin]).sum().unstack().reindex(index=DAYS, columns=COINS); h = piv("held").fillna(0); print(f"\n{p}: coin-days {len(x)}, coins {x.coin.nunique()}, fewest coins a day {int(x.groupby('day').coin.nunique().min())}"); ch = table(h, p)
    net = piv("net").fillna(0).sum(axis=1) / 24; new = net + ch.sum(axis=1) / 100; yr = lambda s: 100 * ((1 + s).prod() ** (365 / len(s)) - 1); fall = lambda s: 100 * (1 - (1 + s).cumprod() / (1 + s).cumprod().cummax()).max(); print("the account at live size, the day files' own costs: %.1f %% a year (worst fall %.1f) -> %.1f (%.1f)" % (yr(net), fall(net), yr(new), fall(new)))
    w = {s["research"]["key"]: s["weight"] for s in d["strategies"]}; import hashlib; w = {hashlib.md5(k.encode()).hexdigest()[:12]: v for k, v in w.items()}; q = T[T.strategy.isin(w)].copy(); q["coin"] = q.coin.replace({"1000SHIB": "SHIB"}); q["t"] = pd.to_datetime(q.t); H = pd.date_range("2025-01-01", "2026-08-31 23:00", freq="h"); tot = pd.DataFrame(0., H, COINS)
    for (s, c), g in q.groupby(["strategy", "coin"]): v = g.drop_duplicates("t", keep="last").set_index("t").position; tot[c] += v.reindex(v.index.union(H)).ffill().reindex(H).fillna(0) * w[s] * d["size"] * cs["coin_scalar"][c + "USD"] * cs["correlation_factor"]
    a = b = 0
    fh = pd.DataFrame({c: file(c).reindex(H, method="ffill", limit=7) for c in COINS}); kh = pd.DataFrame({c: pd.concat([export(PF(c)), api(c)[lambda s: s.index > export(PF(c)).index[-1]]]).reindex(H) for c in COINS}); kh = kh.fillna(fh); z = {}
    for nm, r in (("file", fh), ("Kraken", kh)): z[nm] = 100 * (-(tot * r).sum(axis=1) / 24)
    o = pd.DataFrame(z); n = {2025: 1, 2026: 243 / 365}; o = o.groupby(o.index.year).sum(); o = o.div(pd.Series(n), axis=0); o["change"] = o.Kraken - o.file; print("hour by hour, checker A's positions (no drift between trades):"); print(o.round(2).to_string(), "| strategies", len(set(q.strategy)), "of", len(w))
