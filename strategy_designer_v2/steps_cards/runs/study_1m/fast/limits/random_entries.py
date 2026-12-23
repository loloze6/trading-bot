"""Rule 5 on the real minutes: entries whose side is drawn at random, with the strategies' own distances, must lose about the cost.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/random_entries.py
Every hour, each coin, one order, side drawn at random, a quarter of the money; at 0 (best price on our side), 0.25, 0.5, 1, 2, 3 usual hourly moves; 60 minutes; out 4 hours after the decision, at market.
Written before the result: before costs each distance must be within 3 errors of 0, or its excess explained by the known reversal (a limit order is by itself a small bet that the price comes back: the excess must then grow
with the distance, and vanish when the same minutes are shuffled: each coin's minutes in random order, sides of the candles kept). After costs each must lose. Otherwise the simulator is wrong and nothing further is run. Not variants.
AFTER THE FIRST RUN (2026-12-24): the shuffled minutes still earned at 2 and 3 usual moves (+5.9 +- 2.4, +30.4 +- 5.9 bps): the control as written FAILED. Suspected cause: a shuffled candle keeps its own wick (the low, then the
way back to the close), a real reversal inside one minute that shuffling cannot remove. Test added, its rule written before it ran: `no wicks` = shuffled, each candle cut to its open and close. Prices then have no memory at all: every distance
must be at or under 0 before costs within 3 errors. If not, the fault is in the simulator. `inside the minute of the fill` = the gain from the limit to that minute's close.
Why this can't leak: the side is a coin toss."""
import json, sys, zlib
import numpy as np, pandas as pd, sim, book
def shuffled(a):
    R = np.random.default_rng(zlib.crc32(a["coin"].encode())); n = len(a["c"]); lc = np.log(a["c"]); pc = np.concatenate([[lc[0]], lc[:-1]]); q = R.permutation(n)
    # minutes are shuffled inside blocks of 30 days, so that calm and wild months keep their place
    q = np.concatenate([b + R.permutation(min(43200, n - b)) for b in range(0, n, 43200)]); c = np.cumsum((lc - pc)[q]); p = np.concatenate([[0], c[:-1]]) + lc[0]; b = a | {k: np.exp(p + (np.log(a[k]) - pc)[q]) for k in "ohlc"}
    b["v"] = a["v"][q]; b["tick"] = np.exp(p) * (a["tick"] / a["c"])[q]; b["nxt"] = np.arange(n); return b
def rule(a, k, mix):
    if mix:
        b = shuffled(a)
        if mix == 2: b["h"], b["l"] = np.maximum(b["o"], b["c"]), np.minimum(b["o"], b["c"])
        a.update(b)
    B = sim.bars(a); s = book.swing(B["c"]); w = np.random.default_rng(int(k * 100) + zlib.crc32(a["coin"].encode())).choice([-1., 1.], len(s)); lim = sim.near(a, B["i"], w) if k == 0 else B["c"] * (1 - w * k * s)
    return sim.orders(B["i"], w, np.where(np.isfinite(s), .25, 0), lim, 60, B["i"] + 240)
if __name__ == "__main__":
    out = []
    for mix in [int(x) for x in sys.argv[1:]] or (0, 1, 2):
        for k in (0, .25, .5, 1, 2, 3):
            o = book.result(rule, f"random {('', 'shuffled ', 'shuffled, no wicks ')[mix]}{k}", (k, mix), readings=("as decided",), save=False, verbose=False)[0]; out.append({q: o[q] for q in ("name", "orders filled %", "filled, trades a day", "gain a filled trade, bps", "inside the minute of the fill", "its error", "costs", "after costs", "sharpe before costs", "sharpe", "entries at market %")})
    print(pd.DataFrame(out).to_string(index=False))
    if len(sys.argv) == 1: (sim.HERE / "random_entries.json").write_text("[" + ",\n".join(json.dumps(x) for x in out) + "]\n")
