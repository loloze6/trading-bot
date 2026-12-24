"""Direction 29, depth: 12 rules on the link found, written and committed before the first result.   VENV_PYTHON rules.py test | run     -> rules.json, rules.md
THE BET (measure.py, attack.py): more buyers' money than usual within 1 % of the price comes before a fall, less before a rise; for the market as a whole mostly. A reason, not proved: waiting orders near the price are shown by those who
  hurry least; when everybody waits to buy a little lower, nobody is left to push the price up.
SIGNAL OF A COIN x = (I - its average of the 30 days before) / its deviation of the 30 days before, within 3; I = imbalance within 1 %, average of the past hour (fetch.py). MARKET signal m = average of x over the coins, z = m / its deviation of
  the 30 days before. Past hours only: no regression on the two years here.
THE 12 (every one counted; decided each hour; "held h" = the average of the last h hourly decisions, so 1/h of the money turns each hour):
  the market, all coins the same position, -z/2 within 1:       1 held 24 h | 2 held 120 h | 3 held 24 h, buys only | 4 held 120 h, buys only | 5 held 24 h, only when z is beyond 1 (full size) | 6 held 120 h, the same
  the market, own last moves taken out of m by a regression on the 90 days before, renewed each day (24, 120, 336 h moves; ended 5 days earlier: nothing here looks ahead):      7 held 24 h | 8 held 120 h
  coins against coins, x less the coins' average, rank from -1 to 1, reversed:      9 held 24 h | 10 held 120 h
  both halves:      11 = (1 + 9) / 2 | 12 = (2 + 10) / 2
JUDGE: fast.judge's own code. Prices: Binance futures at H + 1 minute (one can have it), from 2023-02 (the habit needs a month); 9.5 bps a side, funding; 15 bps beside. Coins after their first 90 days. BESIDE: the same on Kraken's hourly closes
  (fast.panel late), one hour late, double cost, falling / flat / rising months, the link with the average coin, and what is left once the market's own move is taken out (its slope on the whole period: a measure).
MARK (rule 4 with rule 18): t at least 2.9 (12 variants), above 0 in 2023 and in 2024, above 0 one bar late, on Binance; and above 0 on Kraken. None of the lines beside can replace a failed mark.
EXPECTED: the 24-hour ones die on the cost; the 120-hour ones between 0 and 1.2 of Sharpe, t under 2: two years are short. The most likely answer: no candidate, a link to keep for a crossing.
Why this can't leak: a row of the book is known a minute after its stamp, decisions are filled a minute after the hour, all averages end at the decision; 2023 and 2024 only."""
import json, sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]; import fast, measure as M
def zed(I):
    x = I - I.rolling(720, min_periods=360).mean(); x = (x / x.rolling(720, min_periods=360).std()).clip(-3, 3); m = x.mean(axis=1).where(x.notna().sum(axis=1) >= 8); return x, m
sd = lambda m: m / m.rolling(720, min_periods=360).std()
def clean(m, at):
    r = np.log(at).diff().mean(axis=1); X = pd.concat({h: r.rolling(h).sum() for h in (24, 120, 336)}, axis=1); o = pd.Series(np.nan, m.index); x, y = X.to_numpy(), m.to_numpy(); ok = np.isfinite(x).all(1) & np.isfinite(y)
    for i in range(1200, len(m), 24):
        a, b = max(0, i - 2160 - 120), i - 120; k = ok[a:b]
        if k.sum() < 720: continue
        A = np.c_[np.ones(k.sum()), x[a:b][k]]; c = np.linalg.lstsq(A, y[a:b][k], rcond=None)[0]; o.iloc[i:i + 24] = y[i:i + 24] - np.c_[np.ones(len(x[i:i + 24])), x[i:i + 24]] @ c
    return o
def rules(I, at):
    x, m = zed(I); live = x.notna(); z = sd(m); q = sd(clean(m, at)); wide = lambda s: pd.DataFrame(np.repeat(s.to_numpy()[:, None], x.shape[1], 1), x.index, x.columns).where(live); hold = lambda p, h: p.fillna(0).rolling(h, min_periods=1).mean()
    a = wide((-z / 2).clip(-1, 1)); e = wide(-np.sign(z).where(z.abs() > 1, 0)); g = wide((-q / 2).clip(-1, 1)); n = live.sum(axis=1); c = (-(2 * (x.rank(axis=1).sub(1)).div(n - 1, axis=0) - 1)).where(n >= 8, axis=0)
    R = {"1 market 24h": hold(a, 24), "2 market 120h": hold(a, 120), "3 market 24h, buys only": hold(a.clip(lower=0), 24), "4 market 120h, buys only": hold(a.clip(lower=0), 120), "5 market 24h, beyond 1": hold(e, 24), "6 market 120h, beyond 1": hold(e, 120), "7 market cleaned 24h": hold(g, 24), "8 market cleaned 120h": hold(g, 120), "9 coins 24h": hold(c, 24), "10 coins 120h": hold(c, 120)}
    R["11 both 24h"] = (R["1 market 24h"] + R["9 coins 24h"]) / 2; R["12 both 120h"] = (R["2 market 120h"] + R["10 coins 120h"]) / 2; return R
hour = pd.Timedelta("1h"); START = "2023-02-01"
def px_binance(at, after):
    c = after.copy()
    for k in c: f = c[k].first_valid_index(); c.loc[:f + pd.Timedelta("90D"), k] = np.nan if f > pd.Timestamp("2022-12-01") else c.loc[:f + pd.Timedelta("90D"), k]
    c.index = c.index - hour; return {"close": c, "bar": "1h", "from": START, "read": "2023 to 2024"}      # the bar that ends at H closes at the price of H + 1 minute
def px_kraken(): p = fast.panel("1h", late=True); return p | {"from": START, "read": "2023 to 2024"}
def daily(p, px, cost=fast.COST, delay=0): h, r, g, c, f, t, n = fast.run(p, px, delay, cost); return (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()
def show(p, B, K, kinds, mk):
    p = p.set_axis(p.index - hour); j = fast.judge(p, B, "x", save=False, verbose=False); o, l = j["as decided"], j["1 bar late"]; d = daily(p, B); assert d.index[-1] <= pd.Timestamp("2024-12-31"); k = fast.judge(p, K, "x", save=False, verbose=False)["as decided"]; w = mk.reindex(d.index).fillna(0); b = float(np.cov(d, w)[0, 1] / w.var()); e = d - b * w
    q = kinds.reindex(d.index.to_period("M").to_timestamp()).to_numpy(); t = lambda v: round(float(v.mean() / v.std() * len(v) ** .5), 2)
    r = {"t": o["t"], "sharpe": o["sharpe"], "before costs": o["sharpe before costs"], "2023": o["sharpe by year"].get(2023), "2024": o["sharpe by year"].get(2024), "one hour late": l["sharpe"], "at 15 bps": fast.sh(daily(p, B, 15e-4)), "double cost": o["at double cost, sharpe"], "Kraken": k["sharpe"], "bps a dollar traded": o["earned per dollar traded, bps (cost 9.5)"], "falling, bps a day": round(1e4 * float(d[q < -.05].mean()), 1), "flat": round(1e4 * float(d[np.abs(q) <= .05].mean()), 1), "rising": round(1e4 * float(d[q > .05].mean()), 1), "link with the market": round(float(d.corr(w)), 2), "t, market out": t(e), "link with the bot, 7 days": o["beside the bot"]["correlation, 7 days"] if "beside the bot" in o else None, "worst fall %": o["worst fall %"], "a day at a 20 % fall, %": o["distance to 2 % a day"]["alone"].get("a day at a 20 % fall, %")}
    r["PASSES"] = bool(o["t"] >= 2.9 and r["2023"] > 0 and r["2024"] > 0 and r["one hour late"] > 0 and r["Kraken"] > 0); return r
def test():
    r = np.random.default_rng(5); at, after, I = M.load(); fake = pd.DataFrame(r.normal(0, .1, at.shape), at.index, at.columns).where(I[1].notna()); nxt = (np.log(after.shift(-24) / after)).fillna(0); K = px_kraken(); B = px_binance(at, after); mk = daily(B["close"].notna() * 1.0, B, 0); k = M.kinds()
    for n, i in (("noise", fake), ("knows the next day", (fake - 2 * nxt).clip(-1, 1).where(I[1].notna()))): R = rules(i, at); print(n, {v: {a: b for a, b in show(R[v], B, K, k, mk).items() if a in ("t", "before costs", "Kraken")} for v in ("1 market 24h", "9 coins 24h", "7 market cleaned 24h")})
    j = fake.copy(); j["2024-06-01":] = 0; a, b = rules(fake, at), rules(j, at); assert all(a[n][:"2024-05-31"].equals(b[n][:"2024-05-31"]) for n in a); at2 = at.copy(); at2["2024-06-01":] *= 1.5; b = rules(fake, at2); assert all(np.allclose(a[n][:"2024-05-31"], b[n][:"2024-05-31"], equal_nan=True) for n in a); print("later books and prices changed, the positions before are the same: ok")
def run():
    at, after, I = M.load(); B, K = px_binance(at, after), px_kraken(); mk = daily(B["close"].notna() * 1.0, B, 0); k = M.kinds(); O = {n: show(p, B, K, k, mk) for n, p in rules(I[1], at).items()}; T = pd.DataFrame(O).T; print(T.to_string()); (HERE / "rules.json").write_text(json.dumps(O, indent=0) + "\n"); (HERE / "rules.md").write_text("| rule | " + " | ".join(T.columns) + " |\n|" + "---|" * (len(T.columns) + 1) + "\n" + "\n".join(f"| {n} | " + " | ".join(map(str, v)) + " |" for n, v in zip(T.index, T.to_numpy())) + "\n")
if __name__ == "__main__": {"test": test, "run": run}[sys.argv[1]]()
