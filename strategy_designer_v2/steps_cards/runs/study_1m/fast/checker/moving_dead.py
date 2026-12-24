"""Direction 21, part 2: what the account should lose on the two coins that died while in list (a), LUNA (2022-05-12) and TOMO (2023-11-14), followed before the author's table exists.
  CACHE=DIR VENV_PYTHON moving_dead.py    -> moving_dead.json       (needs moving_lists.py, rebuild_traded.py)
The daily strategies already rebuilt from their words and proven equal to the engine (rebuild_bot.py, live_high_low.py), where the replay held them in the window of the death: daily bars of Binance's
perpetual, its spot before (volume of each), engine's costs. A coin's loss in the book = weight x the strategy's return on it, one share of 25.
Why this can't leak: windows end at the bar, a position earns from the next close; no bar after the coin's last one, nothing after 2024."""
import json, os, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A, rebuild_bot as R, rebuild_traded as T
from moving_lists import read
D = Path(os.environ["CACHE"]) / "perp1d"
def bars(c, end):
    p = pd.read_pickle(D / f"{c}USDT.pkl"); p = p[p.dollars > 0][:end]; f = D / f"spot_{c}.pkl"
    if not f.exists(): pd.concat([read(k) for k in A.ls(f"data/spot/monthly/klines/{c}USDT/1d/", "Key") if k.endswith(".zip") and k[-11:-4] <= str(p.index[0])[:7]]).sort_index().to_pickle(f)
    s = pd.read_pickle(f)[:p.index[0] - pd.Timedelta("1D")]; d = pd.concat([s, p]); d["volume"] = d.dollars / ((d.high + d.low + d.close) / 3); return d, str(s.index[0])[:10], str(p.index[0])[:10]
if __name__ == "__main__":
    _, _, size, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); names = json.loads((R.J / "names.json").read_text()); back = {v: k for k, v in names.items()}; out = {}
    for c, end in (("LUNA", "2022-05-12"), ("TOMO", "2023-11-14")):
        d, s0, p0 = bars(c, end); k = next(i for i, w in enumerate(R.W) if w["test"]["start"] <= end <= w["test"]["end"]); w = {back[h]: v for h, v in Wt[k].items()}; tot = sum(w.values()); a = R.W[k]["test"]["start"]
        o = {"window": [a, R.W[k]["test"]["end"]], "spot from, perpetual from": [s0, p0], "last closes": {str(t)[:10]: float(v) for t, v in d.close.tail(6).items()}, "strategies held in the window": len(w), "sum of weights": round(tot, 3), "followed": {}}; book = 0.
        for n in R.S:
            if n not in w: continue
            f = R.forecast(n, d).fillna(0); vol = (d.close / d.close.shift(1) - 1).rolling(60).std() * 365 ** .5; m = d.index >= a; p = d.close[m].to_numpy(); x = pd.DataFrame(R.account(f[m].to_numpy(), vol[m].to_numpy(), p, p, R.S[n][1], R.SLIP["slippage_bps"]["default"] / 1e4, R.SLIP["fee_bps"] / 1e4), d.index[m], ["pos", "V"]); r = x.V.pct_change().fillna(0); l = x.pos.shift(1).fillna(0)
            o["followed"][f"{n} {R.S[n][0]}"] = {"weight": round(w[n], 4), "last 8 days: position held, coin's day %, return %": {str(t)[:10]: [round(float(l[t]), 4), round(100 * float(d.close.pct_change()[t]), 1), round(100 * float(r[t]), 2)] for t in x.index[-8:]}, "window's return on it %": round(100 * float(x.V.iloc[-1] - 1), 2)}; book += w[n] * r
        o["book, of these strategies, share of 25, % of the account at size 1, last 8 days"] = {str(t)[:10]: round(100 * float(v) / 25, 4) for t, v in book.tail(8).items()}; o["weight followed, of all"] = round(sum(w[n] for n in R.S if n in w) / tot, 2); out[c] = o
    print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
