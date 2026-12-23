"""The study's checks 1 and 2 on learning_trees_4h: could its prices be had, and does it need Binance's prices? Written 2026-12-24 before any of these results.
  VENV_PYTHON had.py teach fed|own     -> LEARN_CACHE/said_kraken_<...>.pkl          VENV_PYTHON had.py table     -> results/had.json, results/had.md
Signals from: binance = the candidate as it is; fed = the same trees taught on Binance's hours WITHOUT the 5 volume signals (Kraken's volumes are another crowd's), then given signals made from
KRAKEN's own hours; own = taught on Kraken's hours too, from 2016, same 35 signals. fed and own are 2 more variants (17 in all; the bar stays t 2.9).
Filled at: Binance's close; the average price of its 1st, 2nd, 5th, 15th minute after the close; Kraken's last trade (fast.panel, as before); Kraken's FIRST TRADE AFTER the signal (none in the hour: wait).
WRITTEN BEFORE: the candidate stands only if, filled in the 1st minute on Binance, t is at least 2.9 at 9.5 bps and its Sharpe is above 0.5 at 15 bps; and the same on Kraken's first trade after the
signal at 9.5 bps with t at least 2.9. The bot needs no other data source if `fed` or `own` passes both on Kraken's first trade. EXPECTED: 1st minute 3.3 to 3.7; Kraken's first trade 2 to 2.8;
fed and own about half a Sharpe lower than binance.
Why this can't leak: signals from the hour's close and before; every fill is after it; walk.py's training cut."""
import json, sys
import pandas as pd
import walk as W, signals as S, fast, figures as G
OUT5 = ("volume1", "takers1", "volume24", "takers24", "trade size"); POS = lambda s, w, b, m: W.rule((s * w * b["s"] * 2).where(b["age"] >= m))
def kraken(): p = fast.panel("1h"); q = {k: p[k] for k in ("open", "high", "low", "close")}; q["value"] = p["volume"] * p["close"]; q["trades"] = q["taker"] = q["value"] * float("nan"); q = {k: v.loc[:, p["close"].notna().any()] for k, v in q.items()}; return p, q
if sys.argv[1] == "teach":
    p, q = kraken(); Xk, bk = S.build(None, p=q); Xk = {k: v for k, v in Xk.items() if k not in OUT5}; assert len(Xk) == 35
    if sys.argv[2] == "own": s, w, *_ = W.walk("trees", 4, Xk, bk, bk["close"])
    else:
        X, b = S.build(fast.COINS); ix = b["close"].index; join = lambda x, y: pd.concat([x, y.reindex(ix).add_prefix("k.")], axis=1); XX = {k: join(X[k], Xk[k]) for k in Xk}; bb = {k: join(b[k], bk[k]) for k in b}
        teach = bb["close"].notna(); teach[[c for c in teach if c.startswith("k.")]] = False; s, w, *_ = W.walk("trees", 4, XX, bb, bb["close"], teach=teach); s, w = (z[[c for c in z if c.startswith("k.")]].rename(columns=lambda c: c[2:]) for z in (s, w))
    pd.to_pickle({"size": s, "way": w, "pos": POS(s, w, bk, 720)}, S.CACHE / f"said_kraken_{sys.argv[2]}.pkl"); print(sys.argv[2], "taught", flush=True)
else:
    X, b = S.build(fast.COINS); C = b["close"].where(b["age"] >= 2160)["2018-04-01":]; C = C.loc[:, C.notna().any()]; z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); P = {"binance": POS(z["size"], z["way"], b, 2160)} | {k: pd.read_pickle(S.CACHE / f"said_kraken_{k}.pkl")["pos"] for k in ("fed", "own")}
    p, _ = kraken(); K = p["close"]["2018-04-01":]; K = K.loc[:, K.notna().any()]; F = G.first_trade(p)["2018-04-01":][list(K)]; at = {"Binance, the close": C} | {f"Binance, minute {k}": G.filled(k, C) for k in (1, 2, 5, 15)} | {"Kraken, last trade": K, "Kraken, first trade after": F}
    common = C.loc[:, [c for c in C if c in K]].where(K.reindex(C.index).ffill().notna()); at["Binance minute 1, only Kraken's coins and days"] = G.filled(1, common); out = {f"{s} | {a}": G.figures(x, c) for s, x in P.items() for a, c in at.items()}
    out["hours without a trade, of 100"] = {"Kraken to 2021": round(100 * float(1 - K.notna().sum().sum() / K.ffill().notna().sum().sum()), 1), "Binance": round(100 * float(1 - C.notna().sum().sum() / C.ffill().notna().sum().sum()), 2), "Binance, minute 1": round(100 * float(1 - at["Binance, minute 1"].notna().sum().sum() / C.notna().sum().sum()), 2)}
    (W.RES / "had.json").write_text(json.dumps(out, indent=1) + "\n"); cols = ["9.5 bps", "t", "15 bps", "20 bps", "9.5 bps, late", "15 bps, late", "bps a dollar traded"]; t = "| Signals from | Filled at | " + " | ".join(c.replace("9.5 bps", "Sharpe 9.5 bps") for c in cols) + " | By year |\n|" + "---|" * (len(cols) + 3) + "\n" + "\n".join(f"| {k.split(' | ')[0]} | {k.split(' | ')[1]} | " + " | ".join(str(v[c]) for c in cols) + " | " + " ".join(str(x) for x in v["by year"].values()) + " |" for k, v in out.items() if " | " in k) + f"\n\nHours without a trade, of 100: {out['hours without a trade, of 100']}\n"; (W.RES / "had.md").write_text(t); print(t)
