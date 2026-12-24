"""Finding 42, part 2: the replay from 2022 at each coin's and year's own cost, at Kraken's mark, both together, on 82 % of the trades or all of them. Own weights, funding and account.
  CACHE=DIR VENV_PYTHON cost_mark.py    -> cost_mark.json     (CACHE/by_coin.csv: the study's costs; needs rebuild_traded.py, fetch_mark.py, rerun_intraday.py)
A coin without a figure in a year takes its next one; 2,500 USD: 0.65 less in 2022 and 2023 (the study's stated choices). Size: a 20 % worst fall over the whole stretch, also the size known at the end of 2024.
Why this can't leak: finished positions and past prices to 2026-08-31, read before for this figure; the size from the whole stretch IS hindsight, so the other is shown."""
import hashlib, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from my_judge import COINS
import rebuild_traded as T
from mark_reprice import closes
B = pd.read_csv(T.CACHE / "by_coin.csv", index_col=0); num = lambda s: pd.to_numeric(s.astype(str).str.split("±").str[0], errors="coerce"); Y = range(2022, 2027)
def costs(col, less=0.):
    out = {}
    for c in COINS:
        v = [float(num(B[col.format(y)])[c]) - (less if y < 2024 else 0) for y in Y]
        for i in (3, 2, 1, 0): v[i] = v[i + 1] if np.isnan(v[i]) else v[i]
        out.update({(c + "USD", y): z for y, z in zip(Y, v)})
    return out
def size(d):
    lo, hi = 0., 40.
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if T.fall(d.to_numpy() * m) < .2 else (lo, m)
    return round(lo, 2)
if __name__ == "__main__":
    P, _, _, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); D = {}
    for c in COINS:
        for b in ("1d", "4h", "1h"): L, M = closes(c, b); D[c, b] = (M / M.shift(1) - L / L.shift(1)).fillna(0)
    E = {b: pd.concat({c + "USD": D[c, b] for c in COINS}) for b in ("1d", "4h", "1h")}; parts = []
    for k, w in Wt.items():
        a, z = T.W[k]["test"]["start"], T.W[k]["test"]["end"]
        for h, v in w.items():
            q = P[h]; dd = q.index.get_level_values(0); q = q[(dd >= a) & (dd <= z)] * v; bar = T.ROWS[h]["bar"]
            if bar == "1d": q["fix"] = q.prev_pos * E[bar].swaplevel().reindex(q.index).fillna(0)
            else:
                x = pd.read_pickle(T.CACHE / "bars" / (hashlib.md5(h.encode()).hexdigest()[:12] + ".pkl")); x = x[x.window == f"w{k + 1}"].copy(); x["t"] = pd.to_datetime(x.timestamp).dt.tz_localize(None); x = x.sort_values(["coin", "t"]); hold = x.groupby("coin").position.shift(1).fillna(0)
                s = pd.Series(hold.to_numpy() * E[bar].reindex(pd.MultiIndex.from_arrays([x.coin, x.t])).fillna(0).to_numpy()).groupby([x.t.dt.normalize().to_numpy(), x.coin.to_numpy()]).sum(); s.index.names = ["day", "coin"]; q["fix"] = s.reindex(q.index).fillna(0) * v
            parts.append(q.reset_index())
    X = pd.concat(parts).groupby(["day", "coin"])[["ret", "prev_pos", "turn", "fix"]].sum().reset_index(); sl = T.COST["slippage_bps"]; X["g"] = X.ret + X.turn * X.coin.map({c + "USD": (T.COST["fee_bps"] + sl.get(c + "USD", sl["default"])) / 1e4 for c in COINS}); days = pd.date_range("2022-01-01", "2026-08-31"); F = pd.concat({c + "USD": T.rates(c, days) for c in COINS}); X["f"] = F.reindex(pd.MultiIndex.from_arrays([X.coin, X.day])).to_numpy(); n = X.groupby("day").coin.nunique(); key = list(zip(X.coin, X.day.dt.year))
    K = {"9.5 bps everywhere": np.full(len(X), 9.5), "own cost, 250 USD": np.array(list(map(costs("{}").get, key))), "own cost, 2,500 USD": np.array(list(map(costs("{}, 2,500", .65).get, key)))}; assert not any(np.isnan(c).any() for c in K.values())
    def day(c, mark, share): return ((X.g - X.turn * c * 1e-4 * share - X.prev_pos * X.f + (X.fix if mark else 0)).groupby(X.day).sum() / n).fillna(0)
    sh = lambda d: round(float(d.mean() / d.std() * 365 ** .5), 2); out = {"bps paid by year": {k: {int(y): round(float((c * X.turn)[X.day.dt.year == y].sum() / X.turn[X.day.dt.year == y].sum()), 1) for y in Y} for k, c in K.items()}}
    def line(d):
        t = T.table(d); s = t["size"]; e = d["2025":]; s24 = size(d[:"2024"]); r = lambda z, s: [round(100 * float(z.mean() * s), 3), round(100 * float(np.expm1(np.log1p(z * s).mean())), 3)]
        return t | {"sharpe by year": {int(y): sh(v) for y, v in d.groupby(d.index.year)}, "sharpe from 2025": sh(e), "a day %, plain and compounded: whole": r(d, s), "a day %, plain and compounded: from 2025": r(e, s), "error of the plain day from 2025": round(100 * float(e.std() * s / len(e) ** .5), 3), "a year from 2025": t["from 2025"], "size known at the end of 2024, then from 2025: a year, worst fall": [s24, round(100 * (float((1 + e * s24).prod()) ** (365 / len(e)) - 1), 1), round(100 * float(T.fall(e.to_numpy() * s24)), 1)], "worst fall from 2025 at the whole's size": round(100 * float(T.fall(e.to_numpy() * s)), 1)}
    for m in (False, True):
        for share in (.82, 1.):
            for k, c in K.items(): nm = f"{k}, {'mark' if m else 'last trade'}, {'82 % of the trades' if share < 1 else 'every trade'}"; out[nm] = line(day(c, m, share)); print(nm, json.dumps(out[nm]), flush=True)
    out["own cost, 250 USD, mark, 82 %, the cost 1 bp higher, 1 bp lower: a year, from 2025"] = [[T.table(day(K["own cost, 250 USD"] + u, True, .82))[k] for k in ("a year", "from 2025")] for u in (1, -1)]; print(out[list(out)[-1]])
    s = T.table(day(K["own cost, 250 USD"], True, .82))["size"]; o = (X.turn * .82 * s / X.day.map(n)); o = o[o > 0]; big = float((o * o).sum() / o.sum()); out["money one coin trades in a day, share of the account: middle, weighted by money"] = [round(float(o.median()), 4), round(big, 4)]; out["account at which that weighted order is 250, 2,500 USD (one order a coin a day)"] = [round(250 / big), round(2500 / big)]; print({k: out[k] for k in list(out)[-2:]}, out["bps paid by year"]); (T.Path(__file__).with_suffix(".json")).write_text(json.dumps(out, indent=1) + "\n")
