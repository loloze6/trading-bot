"""Direction 21, part 8: the settled coins (c), list and account, and the full table's main lines, made again (70 strategies).
  CACHE=DIR VENV_PYTHON moving_settled.py THEIR_moving_FOLDER    -> moving_settled.json    (needs moving_lists.py's daily bars, moving_fetch.py, rebuild_traded.py)
(c): among the 25 most traded in each of the 4 quarters before, money traded the day before the quarter; my own lists from 2021-Q1.
Why this can't leak: a list uses the quarters before; finished positions; 2022 to 2024."""
import hashlib, json, os, re, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import rebuild_bot as R
from moving_fetch import coin as fetch
from moving_lists import FINAL, NOT, base
from moving_positions import OURS
C = Path(os.environ["CACHE"]); M = Path(sys.argv[1]); DAYS = pd.date_range("2022-01-01", "2024-12-31"); sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2); yr = lambda d: {int(y): sh(v) for y, v in d.groupby(d.index.year)}
V = pd.DataFrame({f.stem: z.dollars for f in (C / "perp1d").glob("*USDT.pkl") if re.fullmatch(r"[A-Z0-9]+USDT", f.stem) and base(f.stem) not in FINAL | NOT for z in [pd.read_pickle(f)] if len(z)}); V = V.astype(float).sort_index(); first = V.apply(pd.Series.first_valid_index)
def ranked(q): q = pd.Timestamp(q); s = V[q - pd.DateOffset(months=3):q - pd.Timedelta("1D")].sum(); return list(s[(first <= q - pd.Timedelta("90D")) & (V.loc[q - pd.Timedelta("1D")] > 0)].sort_values(ascending=False).index)
Q = [str(q.date()) for q in pd.date_range("2021-01-01", "2024-10-01", freq="QS")]; RK = {q: ranked(q) for q in Q}; A = {q: RK[q][:25] for q in Q}
mine = {q: {p for p in A[Q[i - 1]] if all(p in A[Q[i - j]] for j in (2, 3, 4)) and p in RK[q]} for i, q in enumerate(Q) if q >= "2022"}; T = json.loads((M / "tables/settled.json").read_text())["c"]; L = json.loads((M / "tables/lists.json").read_text())
out = {"(c), quarters that differ": {q: [sorted(set(T[q]) - mine[q]), sorted(mine[q] - set(T[q]))] for q in T if set(T[q]) != mine[q]}, "seats, ours and others": [sum(p[:-4] in OURS for v in T.values() for p in v), sum(p[:-4] not in OURS for v in T.values() for p in v)]}
Wt = pd.read_pickle(C / "keep.pkl")[3]; P, used, asked = [], set(), set()
for k in range(18, 27):
    for h, v in Wt[k].items():
        n = hashlib.md5(h.encode()).hexdigest()[:12]; asked.add(n)
        for d in ("days", "days_c"):
            f = M / d / f"{n}.csv.gz"
            if f.exists(): used.add(n); q = pd.read_csv(f, parse_dates=["day"]); q = q[q.window == f"w{k + 1}"]; P.append(pd.DataFrame({"day": q.day, "coin": q.coin.str[:-3], "w": k, "n": n, "ret": q.ret.fillna(0) * v, "pos": q.prev_pos.fillna(0) * v, "turn": q.turn.fillna(0) * v}))
P = pd.concat(P); out["strategies held, with a file"] = [len(asked), len(used)]; out["coin-days counted twice"] = int(P.duplicated(["day", "coin", "n"]).sum()); x = P.groupby(["day", "coin"])[["ret", "pos", "turn"]].sum()
U = {n: x[n].unstack().reindex(DAYS) for n in x}; names = U["ret"].columns; [fetch(c) for c in names]; have = U["ret"].notna(); s = R.SLIP["slippage_bps"]; eng = pd.Series({c: (R.SLIP["fee_bps"] + s.get(c + "USD", s["default"])) / 1e4 for c in names}); g = U["ret"].fillna(0) + U["turn"].fillna(0) * eng; pos, turn = U["pos"].fillna(0), U["turn"].fillna(0)
F = pd.DataFrame({c: pd.read_pickle(C / f"mv/f_{c}.pkl").reindex(DAYS) for c in names}); F = F.where(F.notna(), np.where(pos > 0, .000237, 0)); last = np.array([pd.read_pickle(C / f"mv/p_{c}.pkl").index[-1] for c in names], "datetime64[ns]")
def member(d):
    m = pd.DataFrame(False, DAYS, names)
    for q, v in d.items(): m.loc[q:pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), [p[:-4] for p in v if p[:-4] in names]] = True
    return m & (DAYS.to_numpy("datetime64[ns]")[:, None] <= last[None])
top = member(L["top12"]); our = pd.Series({c: c in OURS for c in names}); fx = pd.DataFrame(np.tile(our.to_numpy(), (len(DAYS), 1)), DAYS, names) & (DAYS.to_numpy("datetime64[ns]")[:, None] <= last[None])
def book(m): now, was = m & have, m.shift(1, fill_value=False) & have; t = turn * now + pos.abs() * (now != was); r = g * now - t * np.where(top, 9.5e-4, 15e-4) * .82 - pos * F * now; return (r.sum(axis=1) / now.sum(axis=1).replace(0, np.nan)).fillna(0)
c, a = member(T), member(L["a"]); B = {"(a)": a, "fixed": fx, "(a), ours": a & our, "(a), others": a & ~our, "(c)": c, "(c), ours": c & our, "(c), others": c & ~our, "(c) from my list": member({q: list(v) for q, v in mine.items()})}; K = {k: book(m) for k, m in B.items()}; out["sharpe"] = {k: [sh(v), yr(v)] for k, v in K.items()}
def err(p, q): Z = np.c_[p, q][:1080].reshape(36, 30, 2); rng = np.random.default_rng(1); f = lambda y: y.mean(0) / y.std(0, ddof=1) * 365 ** .5; d = [np.subtract(*f(Z[rng.integers(0, 36, 36)].reshape(-1, 2))) for _ in range(2000)]; return [round(float(np.subtract(*f(np.c_[p, q]))), 2), round(float(np.std(d)), 2)]
out["difference, error: (c) others less ours; (c) less fixed; (c) less (a)"] = [err(K["(c), others"], K["(c), ours"]), err(K["(c)"], K["fixed"]), err(K["(c)"], K["(a)"])]
out["(c), others without one coin"] = {z: sh(book(c & ~our & (names != z))) for z in ("SOL", "BNB", "LINK", "MATIC")}; out["(c), ours without one coin"] = {z: sh(book(c & our & (names != z))) for z in ("DOGE", "XRP", "BTC", "ETH")}
print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
