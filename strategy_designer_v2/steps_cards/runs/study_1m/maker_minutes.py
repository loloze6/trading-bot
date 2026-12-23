"""F12 again, in minutes: an order that rests an hour loses (maker.py) because the price goes on in the trade's direction. Does one that rests
a few minutes, then pays, cost less than paying at once?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/maker_minutes.py fetch | read
Rules, written before the result (2026-12-23):
- Trades: maker.py's (v28's net change of position, decided at 00:00 UTC, weight = its size), every 3rd day from 2024-01-01 to 2026-08-31,
  on Kraken Futures' one-minute candles (public, no key).
- Every cost is against the price at the decision (the last trade before 00:00). Everything starts at the end of minute 0.
- Taker: 5 bps + half the spread + the move since the decision. Maker N (N = 2, 5, 15 minutes): rests at minute 0's close -/+ half the spread;
  FILLED (strict) when a trade in minutes 1 to N goes through it by half a spread more: 2 bps + the limit against the decision price;
  else a taker order at the close of minute N. The looser reading (filled when touched) is shown beside.
- Worth building if, on the STRICT reading, one N costs at least 2 bps less than taker and the gain is over 3 errors. 3 variants.
Why this can't leak: an execution measure on finished trades; each fill reads the minutes after the order only."""
import json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cap, maker
F = cap.v28_days.CACHE / "minutes.pkl"
def jobs():
    T = maker.trades(); T = T[(T.index >= "2023-12-31") & (T.index < "2026-08-31")]; T = T[::3]
    s = T.stack(); s = s[s.abs() > 1e-3]; return [(c, d, x) for (d, c), x in s.items()]
def one(j):
    c, d, x = j; t = int((d + pd.Timedelta(days=1)).timestamp()); s = {"BTCUSD": "XBTUSD"}.get(c, c)
    u = f"https://futures.kraken.com/api/charts/v1/trade/PF_{s}/1m?from={t-900}&to={t+960}"
    for i in range(5):
        try:
            k = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=20).read())["candles"]
            return {"coin": c, "day": d, "x": x, "k": [((q["time"] // 1000 - t) // 60, float(q["open"]), float(q["high"]), float(q["low"]), float(q["close"]), float(q["volume"])) for q in k]}
        except Exception: time.sleep(1 + 2 * i)
    return {"coin": c, "day": d, "x": x, "k": []}
def read():
    D, _ = cap.depth(); rows, bad = [], 0
    for r in pd.read_pickle(F):
        k = {q[0]: q for q in r["k"]}; before = [q for m, q in k.items() if m < 0]
        if not before or any(m not in k for m in range(16)) or r["coin"][:-3] not in D.index: bad += 1; continue
        p0 = max(before)[4]; h = D.loc[r["coin"][:-3]].iloc[0] / 1e4; s = np.sign(r["x"]); m0 = k[0][4]; lim = m0 * (1 - s * h)
        o = {"day": r["day"], "w": abs(r["x"]), "taker": 5 + h * 1e4 + s * (m0 / p0 - 1) * 1e4, "h": h}
        for n in (2, 5, 15):
            for how, gap in (("strict", h), ("touch", 0)):
                b = lim * (1 - s * gap); f = any(k[m][5] > 0 and ((k[m][3] < b or (how == "touch" and k[m][3] <= b)) if s > 0 else (k[m][2] > b or (how == "touch" and k[m][2] >= b))) for m in range(1, n + 1))
                o[f"fill{n}{how}"] = f; o[f"{n}{how}"] = 2 + s * (lim / p0 - 1) * 1e4 if f else 5 + h * 1e4 + s * (k[n][4] / p0 - 1) * 1e4
        rows.append(o)
    T = pd.DataFrame(rows); W = T.w.sum(); out = {"trades": len(T), "left out": bad, "taker": round(float((T.taker * T.w).sum() / W), 2)}
    for n in (2, 5, 15):
        for how in ("strict", "touch"):
            g = (T.taker - T[f"{n}{how}"]); m = (g * T.w).sum() / W; e = (((g - m) * T.w).groupby(T.day).sum() ** 2).sum() ** .5 / W
            out[f"{n} min {how}"] = {"bps": round(float((T[f"{n}{how}"] * T.w).sum() / W), 2), "gain": round(float(m), 2), "error": round(float(e), 2), "filled": round(float((T[f"fill{n}{how}"] * T.w).sum() / W), 2)}
    for a, b in out.items(): print(a, b)
    (HERE / "maker_minutes.json").write_text(json.dumps(out, indent=1) + "\n")
if __name__ == "__main__":
    if sys.argv[1] == "read": read()
    else:
        J = jobs(); print(len(J), "requests", flush=True); t = time.time()
        with ThreadPoolExecutor(8) as ex: got = list(ex.map(one, J))
        pd.to_pickle(got, F); print("done", round(time.time() - t), "s; empty", sum(not g["k"] for g in got), flush=True)
