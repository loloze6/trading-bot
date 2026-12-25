"""The main lines of part 4 again, by other code: whole tables of weights, no loop over days, own list, own costs.   VENV_PYTHON -W ignore opposites/again.py
Why this can't leak: lists of the 90 days before each month, sizes and lead shifted by one day; nothing after 2026-08-31."""
import numpy as np, pandas as pd, one_coin as o
PC, PV, SC, SV, F = o.tables(); B = pd.read_csv("/root/opposites/bot_days.csv.gz", parse_dates=["day"]); b = B[B.book == "replay"].set_index("day").gain_our_cost; b = b.reindex(pd.date_range(b.index[0], "2026-08-31")).fillna(0); S = lambda x: x.mean() / x.std() * 365 ** .5
def side(C, V, fund, lo, hi, a, z, least):
    C = C.loc[:, [c for c in C if o.h.base(c) not in o.NOT]]; m90 = V[C.columns].fillna(0).rolling(90, min_periods=1).sum(); old = C.notna().cummax().shift(89).fillna(False).astype(bool); m90 = m90.where(old & C.notna()); first = pd.date_range(a, z, freq="MS"); W = pd.DataFrame(np.nan, pd.date_range(a, z), C.columns); K = W.copy()
    for s in first:
        r = m90.loc[s - o.D1].rank(ascending=False, method="first") - 1; pick = r[(r >= lo) & (r < hi)].index.drop("BTCUSDT", errors="ignore")
        if len(pick) >= least: W.loc[s] = 0.; W.loc[s, pick] = -1 / len(pick); W.loc[s, "BTCUSDT"] = 1.; K.loc[s] = [o.rate(c, r[c], s) if pd.notna(r[c]) else np.nan for c in C]
    W = W.groupby(W.index.to_period("M")).ffill(); K = K.groupby(K.index.to_period("M")).ffill(); r = C.ffill().pct_change(fill_method=None).reindex(W.index); f = fund.reindex(index=W.index, columns=C.columns).fillna(0) if fund is not None else pd.DataFrame(0., W.index, C.columns).assign(BTCUSDT=.000237); mv = (W * r).sum(axis=1, min_count=1); g = mv - (W * f).sum(axis=1); after = (W * (1 + r)).div(1 + g, axis=0); after = after.fillna(0); nxt = W.shift(-1); trade = (nxt.fillna(0) - after).abs(); rate = K.shift(-1).where(nxt.notna() & K.shift(-1).notna(), K).fillna(25e-4); c = (trade * rate).sum(axis=1).where(nxt.notna().any(axis=1), 0)
    # correction at the evening of a month's last day is paid by the next month's first day in pair.py; here it is paid the same evening
    return pd.DataFrame({"net": g - c, "lead": -(mv - r.BTCUSDT) - r.BTCUSDT, "enter": (W.abs() * K).sum(axis=1)})[W.notna().any(axis=1)]
for n, lo, hi, least in (("A", 0, 60, 8), ("B", 100, 160, 15)):
    d = pd.concat([side(SC, SV, None, lo, hi, "2018-01-01", "2021-12-31", least), side(PC, PV, F, lo, hi, "2022-01-01", "2026-08-31", least)]); L = d.lead.rolling(90, min_periods=90).sum().shift(1); on = (L <= 0).astype(float).where(L.notna()); on = on.fillna(1.); size = lambda x: .1 / (x.rolling(90, min_periods=60).std().shift(1) * 365 ** .5); y = on * d.net - on.diff().abs().fillna(0) * d.enter
    u = pd.DataFrame({"bot": size(b) * b, "plain": size(d.net) * d.net, "rule": size(d.net) * y, "L": L}).dropna()
    for a in ("2018", "2022"): v = u[a:]; print(n, "from", max(a, str(v.index[0].date())), "bot %.2f, plain less bot %+.2f, rule less bot %+.2f" % (S(v.bot), S(.75 * v.bot + .25 * v.plain) - S(v.bot), S(.75 * v.bot + .25 * v.rule) - S(v.bot)))
