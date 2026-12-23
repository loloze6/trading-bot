"""After fast.py's correction of the per-trade cost (2026-12-24): every saved saying judged again, no model taught again; and the signals shared (rule 15).
  VENV_PYTHON again.py      -> results/<...>_real.json ("binance", "kraken" replaced), results/table.md by walk.py table, share/signals/learning_<...>.csv.gz
Shared: way = the way of the trading rule's position (0 = out), size = the move's size said over the hours ahead (a fraction). Signals on the hours after a coin's first 90 days, 2018-04 to 2021-12.
Why this can't leak: known_at is the close of the hour whose signals were read; every saying comes from a model taught on hours before its quarter."""
import json, sys
from multiprocessing import get_context
import pandas as pd
import walk as W, signals as S, fast
def one(a):
    kind, h, what = a; tag = f"{kind}_{h}h_{what}"; z = pd.read_pickle(S.CACHE / f"said_{tag}.pkl"); amp = (z["size"] * base["s"] * h ** .5).where(base["age"] >= 2160); pos = W.rule(amp * z["way"]); f = W.RES / f"{tag}.json"; o = json.loads(f.read_text()); old = {v: o[v]["as decided"]["sharpe"] for v in ("binance", "kraken") if v in o}
    if what == "random": o["binance"] = fast.judge(pos, fast.panel_from(W.random_prices(base["close"]).where(base["age"] >= 2160)["2018-04-01":], "1h"), tag, save=False, verbose=False); assert old["binance"] == o["binance"]["as decided"]["sharpe"], tag; f.write_text(json.dumps(o, indent=1) + "\n"); return tag
    pb = fast.panel_from(C, "1h"); pk = fast.panel("1h"); pk["close"] = pk["close"]["2018-04-01":]; o["binance"], o["kraken"] = (fast.judge(pos, p, tag, save=False, verbose=False) for p in (pb, pk)); assert old == {v: o[v]["as decided"]["sharpe"] for v in old}, tag; f.write_text(json.dumps(o, indent=1) + "\n")
    return tag, fast.share_signal(f"learning_{kind}_{h}h", pos[C.index[0]:].where(C.notna()), pb, h, amp[C.index[0]:], folder=str(W.HERE / "share"))
if __name__ == "__main__":
    X, base = S.build(fast.COINS); C = base["close"].where(base["age"] >= 2160)["2018-04-01":]
    with get_context("fork").Pool(4) as p: print(p.map(one, [(k, h, w) for w in ("real", "random") for k in ("linear", "trees") for h in (1, 4, 8, 24)], chunksize=1))
