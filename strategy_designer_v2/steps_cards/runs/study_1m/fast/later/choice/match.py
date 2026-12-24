"""Each of our coins, each quarter, with coins of the time of close history and close money traded (RUN.md; rule written before any gain is read).   VENV_PYTHON -W ignore later/choice/match.py   -> later/choice/tables/match.json
Why this can't leak: at a quarter's first day only the quarter before is read: money traded, first price, still traded the day before. No gain, no price change is read here."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "held")]; import held as h
OURS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split(); FINAL = {"ICP", "CVX", "QNT", "MANA"}; D1 = pd.Timedelta("1D"); QS = pd.date_range("2022-01-01", "2026-07-01", freq="QS"); NEAR = 3; TIMES = 2.; OLD = 3 * 365
def table():
    """quarter, coin: money traded in the quarter before, place by it, days since the first price (spot or perpetual)."""
    C, V, SC, SV, F = h.tables(); born = C.apply(pd.Series.first_valid_index); sb = SC.apply(pd.Series.first_valid_index); sb.index = [h.base(p) for p in sb.index]; sb = sb.groupby(level=0).min(); R = []
    for q in QS:
        v = V[q - pd.DateOffset(months=3):q - D1].sum(); ok = [p for p in C if pd.notna(born[p]) and born[p] <= q - 90 * D1 and pd.notna(C.at[q - D1, p]) and V.at[q - D1, p] > 0 and p.endswith("USDT")]; v = v[ok].sort_values(ascending=False)
        v = v[[p for p in v.index if p[:-4] not in FINAL]]
        for k, (p, m) in enumerate(v.items()): f = min(born[p], sb.get(h.base(p), born[p]) if pd.notna(sb.get(h.base(p), born[p])) else born[p]); R.append((str(q.date()), p[:-4], m, k, (q - f).days))
    T = pd.DataFrame(R, columns=["q", "coin", "money", "place", "age"]); T["own"] = T.coin.isin(OURS); return T
def match(T, near=NEAR, times=TIMES):
    out = {}
    for q, t in T.groupby("q"):
        o, c = t[t.own], t[~t.own]; lm, la = np.log(c.money.to_numpy()), np.log(np.minimum(c.age.to_numpy(), OLD)); out[q] = {}
        for r in o.itertuples():
            a, b = np.abs(lm - np.log(r.money)), np.abs(la - np.log(min(r.age, OLD))); ok = np.flatnonzero((a <= np.log(times)) & (b <= np.log(times))); ok = ok[np.argsort(a[ok] ** 2 + b[ok] ** 2, kind="stable")][:near]; out[q][r.coin] = list(c.coin.iloc[ok])
    return out
if __name__ == "__main__":
    T = table(); M = match(T); L = {q: list(t[~t.own & (t.place < 60)].coin) for q, t in T.groupby("q")}
    (H / "tables/match.json").write_text(json.dumps({"match": M, "rule 60": L, "table": {q: {r.coin: [round(r.money / 1e6), int(r.place), int(r.age)] for r in t.itertuples() if r.own or r.coin in set(sum(M[q].values(), [])) | set(L[q])} for q, t in T.groupby("q")}}, indent=0) + "\n")
    for q in M: t = T[(T.q == q) & T.own]; print(q, "coins", (T.q == q).sum(), "ours", len(t), "places", int(t.place.median()), int(t.place.max()), "| no match", [c for c, v in M[q].items() if not v], "| with 3", sum(len(v) == 3 for v in M[q].values()), "| distinct", len(set(sum(M[q].values(), []))), "| and the 60", len(set(sum(M[q].values(), [])) | set(L[q])))
