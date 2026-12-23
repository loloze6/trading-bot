"""Rule 17: `us_buyers`, unchanged, on the 25 coins most traded AT THE TIME, dead ones included; and rule 11: its neighbours, and double cost.  VENV_PYTHON at_the_time_us.py -> at_the_time_us.json
First: scales/share/candles.py, scales/unseen_coins.py fetch. Written before the run (2026-12-24). Not new variants; none may replace the rule.
- The same buying hours (final_us.py). Bought: the members of the day (scales/at_the_time.py), equal money; a coin that leaves the list is sold. 2018-08-26 to 2021-12-31, Binance's prices.
  GOES ON IF Sharpe after costs is at least 0.5 and it still earns one hour late. Beside it, our 25 on the same days and prices.
- Neighbours, a third shorter and longer: level (1.33, 2.67), hours kept (16, 32), days of the usual (20, 40), hours of the average gap (3, 5); on our 25, Kraken's prices, all days.
- Expected: close to our 25's, since the bet is on the whole market and says nothing of a coin.
Why this can't leak: members from the days before; the rest as final_us.py."""
import json, sys, numpy as np, pandas as pd; sys.argv = ["x", "none"]; import wave1 as w, final_us as fu
sys.path[:0] = [str(w.HERE.parent / "scales"), str(w.HERE.parent / "scales/share")]; fast = w.fast; X = fu.old()
def hours(ix, k=2, keep=24, n=720, avg=4):
    x = X.reindex(ix); K = {c: fu.spot(c, "2022-01-01").reindex(ix).ffill() for c in ("BTC", "ETH")}; z = lambda s: w.z(s, n, n * 2 // 3); gap = lambda a, b: z((a / b - 1).rolling(avg).mean())
    a = z(pd.concat([gap(x["coinbase BTC"], K["BTC"]), gap(x["coinbase BTC"], x["bitfinex BTC"]), gap(x["coinbase BTC"], x["binance BTC"]), gap(x["coinbase BTC"], x["deribit BTC"]), gap(x["coinbase ETH"], K["ETH"])], axis=1).mean(axis=1)); return w.extreme(a, keep, k).clip(lower=0)
spread = lambda s, C: pd.DataFrame(np.repeat(s.to_numpy()[:, None], C.shape[1], 1), C.index, C.columns)
def fig(pos, C, M=None, a=None):
    def d(k=0, cost=fast.COST): h, r, g, c, f, t, n = fast.run(pos, {"close": C, "bar": "1h", "from": None}, k, cost); n = n if M is None else M.sum(axis=1).replace(0, np.nan); x = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()[a:]; return (x if a else x[x.ne(0).idxmax():]), g[a:].sum().sum() / t[a:].sum().sum()
    x, e = d(); l = d(1)[0]; t = lambda x: round(float(x.mean() / x.std() * len(x) ** .5), 2); return {"sharpe": fast.sh(x), "t": t(x), "late: sharpe": fast.sh(l), "double cost: sharpe": fast.sh(d(0, 2 * fast.COST)[0]), "a dollar traded, bps": round(1e4 * float(e), 1), "by year": {int(y): fast.sh(v) for y, v in x.groupby(x.index.year) if len(v) > 30}}
if __name__ == "__main__":
    import at_the_time as at; px = at.merged("1h"); C = px["close"]; M = at.members(px, "1h"); s = hours(C.index); R = {}; own = C[px["ours"]]
    ix = fast.panel("1h")["close"].index; assert (hours(ix).reindex(C.index) - s)[at.A:].abs().max() == 0
    R["25 most traded at the time"] = fig(spread(s, C).where(M, 0), C, M, at.A); R["our 25, same days and prices"] = fig(spread(s, own).where(own.notna(), 0), own, None, at.A)
    n = M[at.A:]; R["members that are ours, of 100"] = round(100 * float((n[px["ours"]].sum(axis=1) / n.sum(axis=1)).mean())); K = fast.panel("1h")["close"]
    for k, kw in {"the rule": {}, "level 1.33": dict(k=4 / 3), "level 2.67": dict(k=8 / 3), "kept 16 h": dict(keep=16), "kept 32 h": dict(keep=32), "usual 20 days": dict(n=480), "usual 40 days": dict(n=960), "gap over 3 h": dict(avg=3), "gap over 5 h": dict(avg=5)}.items(): R[k] = fig(spread(hours(K.index, **kw), K), K)
    o = fast.judge(spread(hours(K.index), K), fast.panel("1h"), "us_buyers", save=False, verbose=False)["as decided"]; R["fast.py, the rule"] = o
    for k, v in R.items(): print(k, v, flush=True)
    (w.HERE / "at_the_time_us.json").write_text(json.dumps(R, indent=0) + "\n")
