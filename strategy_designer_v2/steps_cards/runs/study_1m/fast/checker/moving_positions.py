"""Direction 21, part 5: the positions of five daily strategies on every coin of its files, rebuilt from the raw bars, against the author's days/.
  CACHE=DIR VENV_PYTHON moving_positions.py THEIR_moving_FOLDER    -> moving_positions.json      (needs moving_fetch.py)
Perpetual, before it spot of the same coin (joined when the two agree within 5 % and there is no hole over 3 days), carried flat after the last bar, as their RUN.md says. Signals from the plans' words (rebuild_bot.py).
Why this can't leak: windows end at the bar, a position earns from the next close; 2022 to 2024."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import rebuild_bot as R
D = Path(os.environ["CACHE"]) / "mv"; OURS = set("BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split())
def bars(c, carry=True):
    p, s = pd.read_pickle(D / f"p_{c}.pkl"), pd.read_pickle(D / f"s_{c}.pkl"); d = p
    if s is not None and len(s):
        b = s.index.intersection(p.index[:3]); r = float((s.close[b] / p.close[b]).median()) if len(b) else np.nan; s = s[:p.index[0] - pd.Timedelta("1D")]
        if len(s) and abs(r - 1) < .05: g = np.flatnonzero(np.diff(np.append(s.index.values, p.index[:1].values)) > np.timedelta64(4, "D")); s = s.iloc[g[-1] + 1 if len(g) else 0:]; d = pd.concat([s, p])
    d = d[["open", "high", "low", "close", "volume"]]
    if carry: d = d.reindex(pd.date_range(d.index[0], "2024-12-31")); d["close"] = d.close.ffill(); d["volume"] = d.volume.fillna(0); d = d.apply(lambda x: x.fillna(d.close))
    return d
def coin(a):
    c, refs = a; d = bars(c); out = []
    for n, ref in refs.items():
        f = R.forecast(n, d).fillna(0); vol = (d.close / d.close.shift(1) - 1).rolling(60).std() * 365 ** .5; bps = R.SLIP["slippage_bps"].get(c + "USD", R.SLIP["slippage_bps"]["default"]) / 1e4
        for k, q in ref.groupby("window"):
            w = R.W[int(k[1:]) - 1]["test"]; m = (d.index >= w["start"]) & (d.index <= w["end"]); p = d.close[m].to_numpy(); o = pd.DataFrame(R.account(f[m].to_numpy(), np.where(vol[m] > 0, vol[m], np.nan), p, p, R.S[n][1], bps, R.SLIP["fee_bps"] / 1e4), d.index[m], ["pos", "V"]).ffill(); q = q.set_index("day")
            out.append(pd.DataFrame({"n": n, "coin": c, "th_pos": q.prev_pos, "my_pos": o.pos.shift(1).reindex(q.index), "th_ret": q.ret, "my_ret": o.V.pct_change().reindex(q.index)}))
    return pd.concat(out)
if __name__ == "__main__":
    F = Path(sys.argv[1]) / "days"; ref = {n: pd.read_csv(F / f"{n}.csv.gz", parse_dates=["day"]) for n in R.S if (F / f"{n}.csv.gz").exists()}; C = sorted({c[:-3] for r in ref.values() for c in r.coin}); J = [(c, {n: r[r.coin == c + "USD"] for n, r in ref.items() if (r.coin == c + "USD").any()}) for c in C]
    with ProcessPoolExecutor(4) as ex: x = pd.concat(ex.map(coin, J)).reset_index()
    x["bad"] = ((x.th_pos - x.my_pos).abs() > 1e-3) | ((x.th_ret - x.my_ret).abs() > 1e-3); x["held"] = (x.th_pos.abs() > 1e-9) | (x.my_pos.abs() > 1e-9); out = {}
    for t, m in (("ours", x.coin.isin(OURS)), ("the others", ~x.coin.isin(OURS))): y = x[m]; out[t] = {"coins": y.coin.nunique(), "coin-days": len(y), "held": int(y.held.sum()), "differ": int(y.bad.sum()), "differ on": y[y.bad].groupby("coin").size().sort_values(ascending=False).head(8).to_dict(), "sum of returns, theirs, mine": [round(float(y.th_ret.sum()), 3), round(float(y.my_ret.sum()), 3)]}
    print(json.dumps(out, indent=1)); print(x[x.bad].head(12).to_string()); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
