"""Checker B: mark 4 (our 25 coins on Kraken's prices), the months when coins fell, the link with the bot, what it is worth, and the book held by the day with every trade paid (thought of after the number: shown only).   VENV_PYTHON -W ignore rest.py
bot_daily.csv.gz runs past 2024: cut at 2024-12-31 as it is read, nothing later printed or used."""
import sys; from pathlib import Path
import numpy as np, pandas as pd
import base, mine as M
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import fast
Z = "2024-12-31"; px = fast.panel("1h", late=True); C = px["close"]; assert C.index[-1] <= pd.Timestamp(Z + " 23:59"); S = lambda x: "t %.2f sharpe %.2f" % (x.mean() / x.std() * len(x) ** .5, x.mean() / x.std() * 365 ** .5)
bot = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:Z]; pr = base.klines()["close"].ffill(); r = pr.pct_change(fill_method=None); mk = r.where(M.member()).mean(axis=1)[M.FIRST:]; mk = mk.groupby(mk.index.normalize()).sum(); mm = mk.resample("ME").sum()
def own(y, X):
    d = pd.concat([y, *X], axis=1).dropna(); A = np.c_[np.ones(len(d)), d.iloc[:, 1:]]; b, *_ = np.linalg.lstsq(A, d.iloc[:, 0], rcond=None); e = d.iloc[:, 0].to_numpy() - A @ b; s = (e @ e / (len(d) - A.shape[1]) * np.linalg.inv(A.T @ A)[0, 0]) ** .5; return "left a day %.4f%% (t %.2f, plain)" % (100 * b[0], b[0] / s)
def daily_book(w):
    """held from midnight to midnight in units, set back to the hour-0 position each day; every trade paid."""
    c = pr[w.columns]; day = w[w.index.hour == 0]; P = c.groupby(c.index.normalize()).last(); P0 = P.shift(1); live = base.klines()["close"][w.columns].groupby(c.index.normalize()).count() > 0; day = day.where(live, 0); R = (P / P0 - 1).fillna(0); T = day - (day.shift(1) * (1 + R.shift(1))).fillna(0); f = (w * 0 + M.funding().reindex(columns=w.columns).fillna(0)).groupby(w.index.normalize()).sum(); return (day * R - 9.5e-4 * T.abs() - day * f).sum(axis=1)[M.FIRST:], T.abs().sum(axis=1)[M.FIRST:]
for lg in (False, True):
    print("\n## " + ("log of the ratio" if lg else "share (primary)")); w, _ = M.book(log=lg); d, _ = M.judge(w); x = d.net
    o, z = M.book(log=lg, coins=M.OUR); o = o.rename(columns={c: ("PEPE" if c == "1000PEPEUSDT" else c[:-4]) for c in o}).reindex(columns=C.columns); own_seen = C.notna(); z2 = z.rename(columns={c: ("PEPE" if c == "1000PEPEUSDT" else c[:-4]) for c in z}).reindex(index=C.index, columns=C.columns).shift(-1).where(own_seen); s = M.sides(z2).rolling(120, min_periods=1).sum() / 120
    for late in (0, 1): h, rr, g, c, f, t, n = fast.run(s, px, late); y = (g - c - f).sum(axis=1); y = y.groupby(y.index.normalize()).sum(); print("mark 4, our 25 on Kraken's prices" + (", one hour late" if late else ""), S(y), "coins with a figure", int(z2[fast.FIRST:].notna().sum(axis=1).median()))
    m = x.resample("ME").sum(); dn = mm < 0; print("months the list fell %d: %.2f%% a month (t %.1f); rose %d: %.2f%%" % (dn.sum(), 100 * m[dn].mean(), m[dn].mean() / m[dn].std() * dn.sum() ** .5, (~dn).sum(), 100 * m[~dn].mean()))
    j = pd.concat([x, bot], axis=1).dropna(); wk = j.resample("W").sum(); print("link with the bot: days %.2f, weeks %.2f; with the market of the list %.2f;" % (j.corr().iloc[0, 1], wk.corr().iloc[0, 1], x.corr(mk)), own(x, [mk, bot]))
    e = np.cumsum(x); fall = (e.cummax().clip(lower=0) - e).max(); print("worth at 1 dollar held a dollar of account: gain a day %.4f%% = %.1f bps a dollar traded x %.3f of the account traded a day; worst fall %.1f%% of the account; at a 20%% fall x%.2f: %.3f%% a day" % (100 * x.mean(), 1e4 * x.sum() / d.traded.sum(), d.traded.mean(), 100 * fall, .2 / fall, 100 * x.mean() * .2 / fall)); y, t = daily_book(w); print("held by the day, every trade paid:", S(y), "traded a day %.3f" % t.mean())
