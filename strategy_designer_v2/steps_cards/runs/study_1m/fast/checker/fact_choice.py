"""Checker, "our coins against coins that looked the same at the time" (later/choice), taken apart. The engine's coin-days are the author's, taken as given (no engine run here); the match, the gap, its error and the placebos are mine.
  CACHE=DIR VENV_PYTHON fact_choice.py born     first day of every spot pair, Binance's archive -> CACHE/spot_born.json
  CACHE=DIR VENV_PYTHON fact_choice.py match    my match beside theirs (their match.json in CACHE/choice)     -> fact_choice_match.json
  CACHE=DIR VENV_PYTHON fact_choice.py          the gap                                                      -> fact_choice.json
MATCH, from their words: at a quarter's first day, a perpetual in USDT listed 90 days and traded the day before; money traded the quarter before and days since the first price (perpetual or spot, 3 years at most) within a factor of 2; the 3 nearest by squared log distance, not ours.
WRITTEN BEFORE ANY GAP OF MINE (24 December, 17:35 Paris):
 HOLDS          the gap of 2022-24 on my match is within one error of 25, is 2 errors above 0 when coins and quarters are both redrawn, and at most 5 of 100 random sets of as many coins do as well against THEIR alike coins, those sets being centred within 5 euros of 0.
 MORE WEAKLY    the sign stays but one of these fails.
 BROKEN         random sets show half of the gap or more (the method makes it), or no reading keeps 1 error.
 Broken down: other factors 1.5 and 3; 1 and 5 nearest; money only; without ZEC; without our 3 best (and, fairly, without the 3 best AND 3 worst); one vote a quarter; sets drawn among coins STILL TRADED in August 2026 (what choosing among the living gives by itself).
Why this can't leak: the lists read the quarter before; sets of living coins use the future on purpose, to measure what that is worth; no day after 2026-08-31."""
import json, os, re, sys, io, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A
from moving_lists import FINAL, NOT, base, V
C = Path(os.environ["CACHE"]); D1 = pd.Timedelta("1D"); QS = pd.date_range("2022-01-01", "2026-07-01", freq="QS")
OURS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split()
def born():
    P = [k.split("/")[-2] for k in A.ls("data/spot/monthly/klines/", "Prefix")]; P = [p for p in P if re.fullmatch(r"[A-Z0-9]+USDT", p) and base(p) not in FINAL]
    def one(p):
        k = [k for k in A.ls(f"data/spot/monthly/klines/{p}/1d/", "Key") if k.endswith(".zip")]
        if not k: return p, None
        z = zipfile.ZipFile(io.BytesIO(A.get(V + k[0]))); t = float(z.open(z.namelist()[0]).readline().split(b",")[0]); return p, str(pd.to_datetime(t, unit="us" if t > 1e14 else "ms").date())
    with ThreadPoolExecutor(32) as ex: (C / "spot_born.json").write_text(json.dumps(dict(ex.map(one, P))))
def raw():
    f = C / "choice_raw.pkl"
    if f.exists(): return pd.read_pickle(f)
    X = {}
    for p in sorted({f.stem for f in (C / "perp1d").glob("*USDT.pkl")} | {f.stem[:-8] for f in (C / "fd").glob("*_2025-01.pkl")}):
        if base(p) in FINAL | NOT: continue
        x = [pd.read_pickle(C / "perp1d" / f"{p}.pkl") if (C / "perp1d" / f"{p}.pkl").exists() else None, pd.read_pickle(C / "fd" / f"{p}_2025-01.pkl") if (C / "fd" / f"{p}_2025-01.pkl").exists() else None]; x = [v[["close", "dollars"]] for v in x if v is not None and len(v)]
        if x: x = pd.concat(x).sort_index(); X[p[:-4]] = x[~x.index.duplicated()]
    out = tuple(pd.DataFrame({c: x[k] for c, x in X.items()}).asfreq("D")[:"2026-08-31"] for k in ("close", "dollars")); pd.to_pickle(out, f); return out
def table():
    P, M = raw(); M = M.where(M > 0); first = M.apply(pd.Series.first_valid_index); sb = {}
    for p, d in json.loads((C / "spot_born.json").read_text()).items():
        if d: b = base(p); sb[b] = min(sb.get(b, pd.Timestamp(d)), pd.Timestamp(d))
    R = []
    for q in QS:
        a = M[q - pd.DateOffset(months=3):q - D1]; s = a.sum(); ok = [c for c in M if pd.notna(first[c]) and first[c] <= q - 90 * D1 and pd.notna(M.at[q - D1, c]) and c not in STOCKS]; s = s[ok].sort_values(ascending=False)
        R += [(str(q.date()), c, m, k, (q - min(first[c], sb.get(base(c + "USDT"), first[c]))).days) for k, (c, m) in enumerate(s.items())]
    return pd.DataFrame(R, columns=["q", "coin", "money", "place", "age"])
STOCKS = {"PAXG", "XAUT"} | {p[:-4] if p.endswith("USDT") else p for v in [json.loads(Path(__file__).with_name("not_coins.json").read_text())] for p in (v if isinstance(v, list) else sum((x if isinstance(x, list) else [x] for x in v.values()), [])) if isinstance(p, str)}
def alike(t, S, out, near=3, f=2., age=True, money_only=False):
    """t: one quarter's table by coin; S: the coins to match; out: coins that may not serve."""
    c = t[~t.index.isin(out)]; lm, la = np.log(c.money.to_numpy()), np.log(np.clip(c.age.to_numpy(), 1, 1095)); r = {}
    for s in S:
        if s not in t.index: continue
        a, b = np.abs(lm - np.log(t.money[s])), np.abs(la - np.log(min(t.age[s], 1095))); ok = (a <= np.log(f) + 1e-12) & ((b <= np.log(f) + 1e-12) | money_only); d = np.where(ok, a ** 2 + (0 if money_only else b ** 2), np.inf); k = np.argsort(d, kind="stable")[:near]; r[s] = [c.index[i] for i in k if np.isfinite(d[i])]
    return r
if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else ""
    if w == "born": born(); sys.exit()
    T = table()
    if w == "match":
        TH = json.loads((C / "choice/match.json").read_text())["match"]; o = {"coin-quarters of ours: theirs, mine": [sum(len(v) for v in TH.values()), 0], "same 3": 0, "alike coins shared, of 100": [], "mine missing in theirs": {}, "theirs missing in mine": {}}; n = 0
        for q, t in T.groupby("q"):
            m = alike(t.set_index("coin"), OURS, OURS); h = TH[q]; o["coin-quarters of ours: theirs, mine"][1] += len(m)
            for c in m:
                a, b = set(m[c]), set(h.get(c, [])); o["same 3"] += a == b; n += 1; o["alike coins shared, of 100"].append(len(a & b) / max(len(a | b), 1) if a | b else 1.)
                for x in a - b: o["mine missing in theirs"][x] = o["mine missing in theirs"].get(x, 0) + 1
                for x in b - a: o["theirs missing in mine"][x] = o["theirs missing in mine"].get(x, 0) + 1
        o["of coin-quarters"] = n; o["alike coins shared, of 100"] = round(100 * float(np.mean(o["alike coins shared, of 100"]))); print(json.dumps(o, indent=1)); Path(__file__).with_name("fact_choice_match.json").write_text(json.dumps(o, indent=1) + "\n")
