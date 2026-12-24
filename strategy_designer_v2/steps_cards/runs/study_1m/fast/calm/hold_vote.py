"""Beside frozen_vote.md (untouched): could the bot HOLD the vote?   VENV_PYTHON calm/hold_vote.py cache|hold   -> calm/tables/hold_vote.csv, hold_vote.json, frozen_vote_trend_out.csv, frozen_vote_plain_things.csv.gz
Written before looking. The frozen vote is ONE position in the average coin, so its orders are netted already: 25 orders in equal parts. BY COIN = the way the bot would: each idea speaks for each of its coins (position / its `swing before 2022`, less its mean), averaged by coin over the ideas that hold data for it that day; one net position a coin, one order a coin a day.
Both on the same scale (the book's swing before 2022 set to the vote's), held within 2; true cost of the coin and year from 2022, 9.5 bps before; a long pays funding, a short receives nothing; from 01:00 to 01:00 UTC.
Shown: net Sharpe by year, the two factors, gross held and traded a day in % of the account, once the book is sized to a swing of 20 % a year (sized on the days before 2022); the same in dollars for the live setting's account (538 USD, common/path_to_live.md) and 10,000 USD: middle order, share of orders under 1, 5 and 10 USD.
And the constants of the version with the trend OUT, saved: each idea's ten coefficients, and the values the ranks are read against.
EXPECTED: by coin a little better before costs, dearer; in dollars most orders of a 538 USD account are a few dollars. Nothing after 2026-08-31."""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import look1 as L
from look1 import T, HERE
CB = Path.home() / "fade_cache/ideas_side_coin.pkl"
def one(a):
    k, f = a; b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "position", "value"]); b = b[~b.coin.isin([c + "USD" for c in ("ICP", "CVX", "QNT", "MANA")])]; b["t"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None); b = b.sort_values(["coin", "window", "t"]); g = b.groupby(["coin", "window"]); dead = (b.value <= 0).groupby([b.coin, b.window]).cumsum(); b["p"] = g.position.shift(1).fillna(0).where(dead == 0, 0.); b["day"] = b.t.dt.normalize(); return k, b.drop_duplicates(["coin", "day"]).pivot(index="day", columns="coin", values="p").rename(columns=lambda c: c[:-3]).astype("float32")
def cache():
    sys.path.insert(0, str(HERE.parent / "fade")); import data; ks = set(pd.read_csv(T / "frozen_vote.csv").idea); fs = {f.parent.name: f for f in data.STEPS.glob("04_backtest/*/backtests/*/chart_bars.csv.gz") if f.parent.name in ks}
    with ProcessPoolExecutor(4) as ex: D = dict(ex.map(one, sorted(fs.items()), chunksize=4))
    pd.to_pickle(D, CB); print(len(D), "ideas by coin")
def hold():
    import vote as V, fast; Z = pd.read_csv(T / "frozen_vote.csv", index_col=0); D = pd.read_pickle(CB); ix = V.Q.index; coins = [c for c in fast.COINS]; S = np.zeros((len(ix), len(coins))); N = S.copy()
    for k, d in D.items(): x = ((d.reindex(index=ix, columns=coins) - Z.loc[k, "mean before 2022"]) / Z.loc[k, "swing of side x market day before 2022"]).to_numpy(float); ok = np.isfinite(x); S += np.where(ok, x, 0); N += ok
    B = pd.DataFrame(np.where(N > 0, S / np.maximum(N, 1), 0), ix, coins); px = V.HP[V.HP.index.hour == 0]; px.index = px.index.normalize(); r = px.pct_change(fill_method=None).shift(-1).clip(-.9, 3).reindex(index=ix, columns=coins); live = r.notna(); B = B.where(live, 0); nl = live.sum(axis=1).replace(0, np.nan); K = L.cost(); C = pd.DataFrame({c: [K.loc[c, y] if (y >= 2022 and c in K.index) else 9.5 for y in ix.year] for c in coins}, ix) * 1e-4
    v = V.V["all ideas, whole"]; p0 = (v / v["2018":"2021"].std()).clip(-2, 2).fillna(0); W = {"the frozen vote, one position in the average coin": live.astype(float).mul(p0, axis=0).div(nl, axis=0)}; b = B.div(nl, axis=0); b = b / b.sum(axis=1)["2018":"2021"].std(); W["by coin, netted"] = b.clip(-2 / 12, 2 / 12); R, J = [], {}; per = {"2018-21": ("2018-09", "2021"), "2022-26": ("2022", "2026-08-30"), **{str(y): (str(y), str(y) if y < 2026 else "2026-08-30") for y in range(2022, 2027)}}
    for n, w in W.items():
        w = w.fillna(0); g0 = (w * r).sum(axis=1); f = .2 / (g0["2018-09":"2021"].std() * 365 ** .5); w = w * f; t = w.diff().abs(); g = (w * r).sum(axis=1); c = (t * C).sum(axis=1) + w.clip(lower=0).sum(axis=1) * .000237; net = g - c
        for y, (a, z) in per.items(): R.append({"book, sized to 20 % a year before 2022": n, "years": y, "Sharpe before costs": round(V.sh(g[a:z]), 2), "net": round(V.sh(net[a:z]), 2), "t (weeks)": round(V.H.tw(net[a:z]), 1), "gain a day, bps of the account": round(1e4 * float(net[a:z].mean()), 1), "net bps a dollar traded": round(1e4 * float(net[a:z].sum() / t[a:z].sum().sum()), 1), "traded a day, % of the account": round(100 * float(t[a:z].sum(axis=1).mean())), "held, long and short, %": round(100 * float(w[a:z].abs().sum(axis=1).mean()))})
        q = t["2024":"2025"].stack(); q = q[q > 1e-6]; J[n] = {"orders a day": round(len(q) / 731, 1)} | {f"account {u} USD": {"dollars traded a day": round(u * float(t['2024':'2025'].sum(axis=1).mean())), "middle order, USD": round(u * float(q.median()), 2), "orders under 1, 5, 10 USD, %": [round(100 * float((u * q < x).mean())) for x in (1, 5, 10)]} for u in (538, 10000)}
    O = pd.DataFrame(R); O.to_csv(T / "hold_vote.csv", index=False); pd.set_option("display.width", 260); print(O.to_string()); (T / "hold_vote.json").write_text(json.dumps(J, indent=1) + "\n"); print(json.dumps(J, indent=1))
    X = np.c_[np.ones(len(V.Q)), V.Q]; co = {}
    for k in Z.index: e = V.S[k].reindex(ix); m = e.notna().to_numpy() & np.asarray(ix < "2022"); co[k] = np.linalg.lstsq(X[m], e[m], rcond=None)[0]
    pd.DataFrame(co, ["constant", *V.Q.columns]).T.rename_axis("idea").to_csv(T / "frozen_vote_trend_out.csv", float_format="%.8g"); V.K[:"2021"].to_csv(T / "frozen_vote_plain_things.csv.gz", float_format="%.8g", compression={"method": "gzip", "mtime": 0})
if __name__ == "__main__": globals()[sys.argv[1]]()
