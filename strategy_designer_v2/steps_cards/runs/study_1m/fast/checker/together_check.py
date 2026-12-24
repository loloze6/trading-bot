"""fast/together.py rebuilt from the published daily series with own code, then what flatters it.  CACHE=DIR VENV_PYTHON together_check.py -> together.json
Learning is also made again from its published signals (share/signals), on Binance's hours and on Kraken's, one hour late, at 15 and 20 bps; twins read late and on the bot's coins (its own columns).
Days to 2021-12-31 only. Why this can't leak: finished series; a scale uses the days before; nothing is chosen."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import us_buyers as U
from my_judge import closes, funding
H = U.Path(__file__).resolve().parents[1]; sh = U.SH; A, Z = "2018-09-02", "2021-12-31"
def rd(f, c=0): d = pd.read_csv(H / f, index_col=0, parse_dates=True); s = (d[c] if isinstance(c, str) else d.iloc[:, c]).astype(float); return s.groupby(level=0).sum()[A:Z]
def scaled(s):
    v = s.to_numpy(); out = np.full(len(v), np.nan)
    for i in range(60, len(v)): out[i] = v[i] / max(v[max(0, i - 90):i].std(ddof=1), v[:i].std(ddof=1))
    return pd.Series(out, s.index)
def learning(C, late=0, cost=9.5e-4):
    s = pd.read_csv(H / "learning/share/signals/learning_trees_4h.csv.gz", parse_dates=["known_at"]); s = s[s.known_at <= "2021-12-31 23:00"]; w = s.pivot_table(index="known_at", columns="coin", values="way", aggfunc="last"); w.index = w.index - pd.Timedelta(hours=1); w = w.reindex(index=C.index).ffill().reindex(columns=C.columns).fillna(0)
    live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); n = live.sum(axis=1).clip(lower=1); r = C.ffill().pct_change(fill_method=None).where(live).fillna(0); h = w.shift(late).fillna(0).where(C.notna()).ffill().fillna(0).where(live, 0).shift(1).fillna(0); d = pd.Series(C.index.strftime("%Y-%m-%d"), C.index); F = pd.DataFrame({c: d.map(dict(funding(c))).astype(float) for c in C}); F = F.fillna((h > 0) * .000237) / 24
    x = (h * r - h * F - h.diff().abs().fillna(0) * cost).sum(axis=1) / n; return U.day(x)[A:Z], U.day(h.abs().sum(axis=1) / n / 24)[A:Z], U.day(h.diff().abs().sum(axis=1) / n)[A:Z]
def mix(b, c): return .5 * b + .5 * c
if __name__ == "__main__":
    S = {"bot": rd("bot_daily.csv.gz"), "learning": rd("learning/tables/trees_4h_binance_daily_to_2021.csv.gz"), "us_buyers": rd("premium/avg24_long_daily.csv"), "falls": rd("size/falls_daily.csv"), "limits": rd("limits/daily/C k4 half.csv.gz"), "twins": rd("twins/opening_daily.csv.gz", "h")}; days = pd.date_range(A, Z); X = pd.DataFrame(S).reindex(days); out = {"days missing in each series": X.isna().sum().to_dict()}; X = X.fillna(0); them = json.loads((H / "together.json").read_text())
    out["largest gap with their correlations, 1 and 7 days"] = [round(max(abs(k.loc[a, b] - them[n][a][b]) for a in X for b in X), 3) for n, k in (("correlation, days", X.corr()), ("correlation, 7 days", X.groupby(np.arange(len(X)) // 7).sum().corr()))]
    u = X.apply(scaled).dropna(); b = u.bot; out["sharpe alone, same days"] = {c: sh(u[c]) for c in u}; out["half in each: sharpe mine, theirs"] = {c: [sh(mix(b, u[c])), them[f"bot + {c}"]["sharpe"]] for c in u if c != "bot"}; out["the bot"] = [sh(b), them["the bot"]["sharpe"]]
    P = {"20": pd.DataFrame({p.stem: (lambda q: q[q.index.minute == 45])(pd.read_pickle(p).close) for p in (U.CACHE / "15m").glob("*.pkl")})}["20"]; P.index = P.index.floor("h"); P = P.reindex(pd.date_range("2017-08-17 04:00", "2021-12-31 23:00", freq="h")); old = P.apply(lambda s: s.where(s.index >= s.first_valid_index() + pd.Timedelta(days=90))); K = closes("1h")
    V = {"learning, their series": X.learning}; ex = {}
    for n, C, l, c in (("made again on Binance", old, 0, 9.5e-4), ("on Kraken's closes", K, 0, 9.5e-4), ("on Kraken's closes, 1 hour late", K, 1, 9.5e-4), ("on Kraken's closes, 15 bps", K, 0, 15e-4), ("on Kraken's closes, 20 bps", K, 0, 20e-4), ("on Kraken's closes, 1 hour late, 15 bps", K, 1, 15e-4)): V[f"learning {n}"], ex[n], tn = learning(C, l, c)
    out["learning made again: correlation with their days, largest gap"] = [round(float(V["learning made again on Binance"].corr(X.learning)), 4), round(float((V["learning made again on Binance"] - X.learning).abs().max()), 4)]
    for n in ("h", "h late", "j", "j late", "k", "k late"): V[f"twins {n}"] = rd("twins/opening_daily.csv.gz", n).reindex(days).fillna(0)
    out["each version: alone, with half of the bot; by year"] = {}
    for n, s in V.items(): q = scaled(s.reindex(days).fillna(0)).reindex(b.index).fillna(0); m = mix(b, q); out["each version: alone, with half of the bot; by year"][n] = [sh(q), sh(m), {int(y): sh(g) for y, g in m.groupby(m.index.year)}, "corr " + str(round(float(b.corr(q)), 2))]
    out["the bot by year"] = {int(y): sh(g) for y, g in b.groupby(b.index.year)}; wk = lambda s: round(float((w := s.groupby(np.arange(len(s)) // 7).sum()).mean() / w.std() * (365 / 7) ** .5), 2); out["read by week: bot, + learning, + twins"] = [wk(b), wk(mix(b, u.learning)), wk(mix(b, u.twins))]
    # money needed at the size of a 20 % worst fall
    s = X.learning; sig = pd.Series([max(s[max(0, i - 90):i].std(), s[:i].std()) if i >= 60 else np.nan for i in range(len(s))], days); g = ex["made again on Binance"].reindex(days) / sig; size = them["bot + learning"]["distance"]["size there"]; lev = .5 * size / 100 * g.dropna(); out["bot + learning at a 20 % worst fall: learning's part alone, times the account: average, 1 day in 20, most"] = [round(float(lev.mean()), 2), round(float(lev.quantile(.95)), 2), round(float(lev.max()), 2)]
    out["days with no trade, of 100"] = {c: round(100 * float((X[c] == 0).mean())) for c in X}; out["largest day, in usual days"] = {c: round(float(u[c].abs().max()), 1) for c in u}
    f = lambda sb, sc, r: round((.5 * sb + .5 * sc) / (.5 + .5 * r) ** .5 , 2); r1, r2 = float(b.corr(u.learning)), float(b.corr(u.twins)); out["arithmetic, bot at its 1.77 of 2022 on: with learning at 3.8, 1.9, 1; twins 3.2, 1.6, .8"] = [[f(1.77, x, r1) for x in (3.8, 1.9, 1.)], [f(1.77, x, r2) for x in (3.2, 1.6, .8)]]
    U.Path(__file__).with_name("together.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items(): print(k, json.dumps(v))
