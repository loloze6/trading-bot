"""The hourly records lack 8 to 10 coins (their spot hours were not on file when the records were made). What if a strategy trades only the coins
it has a record on? Replay without hindsight from 2022, joined prices, paid costs.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/record_coins.py
The rule, for every strategy and bar: in a window, a coin is traded when the strategy's committed record holds a day of it in an earlier
window. It names no coin and no bar and reads no result. The money of a coin left out is not given to the others.
Honesty: thought of after seeing the hourly strategies lose on those coins (traded.py), so its gain is seen on the days that gave the idea.
Why this can't leak: which coins a record holds before the window is known at its start."""
import gzip, json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import traded as T, joined_replay as jo
jr, STEPS = T.jr, T.STEPS
def frames():
    held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; J = {x: r for x, _, r in jo.jobs()}
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())
    jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); C = {}; out = []
    for x in J:
        d = pd.read_csv(jo.OUT / f"{jo.name(x)}.csv.gz", parse_dates=["day"]); first = T.rd.one(x)[1].reset_index().groupby("coin").day.min(); C[x] = d.assign(first=d.coin.map(first))
    for k, hs in held.items():
        k = int(k)
        if k < 18: continue
        w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls); a, z = W[k]["test"]["start"], W[k]["test"]["end"]
        for h, v in w.items():
            d = C[h]; d = d[(d.day >= a) & (d.day <= z)]; q = d[["ret", "prev_pos", "turn"]].fillna(0) * v
            out.append(pd.DataFrame({"day": d.day, "coin": d.coin, "bar": J[h]["bar"], "known": d["first"] < pd.Timestamp(a), "r": q.ret, "p": q.prev_pos, "t": q.turn}))
    return pd.concat(out)
if __name__ == "__main__":
    x = frames(); y = x.copy(); y.loc[~y.known, ["r", "p", "t"]] = 0; g = lambda z: z.groupby(["day", "coin", "bar"])[["r", "p", "t"]].sum(); out = {}
    h = x.copy(); h.loc[h.bar == "1h", ["r", "p", "t"]] = 0
    for n, z in (("every coin", x), ("only coins with a record", y), ("no hourly strategy at all (shown, not proposed)", h)):
        for c, b in (("paid 9.5", 9.5), ("paid, netting", 9.5 * T.SENT)): out[f"{n}, {c}"] = T.line(T.priced(g(z), b)); print(n, c, out[f"{n}, {c}"])
    for b in ("1d", "4h", "1h"):
        for k in (True, False):
            z = x[(x.bar == b) & (x.known == k)]
            if len(z):
                s = x.copy(); s.loc[~((s.bar == b) & (s.known == k)), ["r", "p", "t"]] = 0; l = T.line(T.priced(g(s))); out[f"{b}, {'with' if k else 'without'} a record alone"] = l; print(b, "record" if k else "NO record", "share of coin-days", round(len(z) / (x.bar == b).sum(), 2), {q: l[q] for q in ("sharpe", "sharpe from 2025", "by year")})
    (HERE / "record_coins.json").write_text(json.dumps(out, indent=1) + "\n")
