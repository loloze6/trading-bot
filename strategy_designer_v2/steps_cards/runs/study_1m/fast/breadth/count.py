"""Separate bets a day. Rules in RUN.md, written before.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore breadth/count.py prove | fetch | read"""
import sys, json, re, time, urllib.request, urllib.parse, urllib.error; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; T = H / "tables"; O = Path("/root/breadth"); END = "2026-08-31"; rg = np.random.default_rng(21)
FUNDS = "GLD SLV CPER USO BNO UNG SPY QQQ FXE FXB FXF IWM EWJ EWG EWU EWZ FXI EWY EWA PPLT PALL CORN WEAT SOYB UGA DBB".split()
def out(X):
    """less b times the list's average move"""
    m = X.mean(1); d = m - m.mean(); b = (X - X.mean(0)).T @ d / (d @ d); return X - np.outer(m, b)
def corr(X): Z = X - X.mean(0); Z = Z / np.sqrt((Z ** 2).sum(0)); return Z.T @ Z
def K(X, cuts=40, g=rg):
    """separate bets: N x N / sum of squared links, the square made of two halves of the days"""
    n, N = X.shape; s = []
    for _ in range(cuts): p = g.permutation(n); a, b = corr(X[p[:n // 2]]), corr(X[p[n // 2:]]); s.append((a * b).sum())
    return N * N / np.mean(s)
def raw(X): c = corr(X); return X.shape[1] ** 2 / (c ** 2).sum()
def oneway(X): return 1 / corr(X).mean()
def prove():
    R = []
    for N, D in ((500, 250), (24, 365), (100, 365)):
        gr = rg.integers(0, 11, N)
        for case in ("1 no link", "2 one common move", "3 common and 11 groups", "4 the same, swings shared, fat tails"):
            c = int(case[0]); a = np.full(N, 0.) if c == 1 else rg.uniform(.3, .8, N); h = np.zeros(N) if c < 3 else rg.uniform(.2, .5, N); e = np.sqrt(np.clip(1 - a ** 2 - h ** 2, .05, None)); sd = np.sqrt(a ** 2 + h ** 2 + e ** 2)
            def draw(D):
                F, G, E = rg.standard_normal(D), rg.standard_normal((D, 11)), rg.standard_normal((D, N)); X = np.outer(F, a) + G[:, gr] * h + E * e
                if c == 4: v = np.exp(np.convolve(rg.standard_normal(D + 20), np.ones(20) / 20 ** .5, "valid")[:D] * .5); X = X * v[:, None] * np.sqrt(3 / rg.chisquare(5, (D, N)))
                return X * .02
            S = (np.outer(a, a) + (gr[:, None] == gr) * np.outer(h, h)) / np.outer(sd, sd); np.fill_diagonal(S, 1)
            if c == 4: shr = None
            true_in = N * N / (S ** 2).sum() if c < 4 else raw(np.vstack([draw(20000) for _ in range(3)])); big = np.vstack([draw(20000) for _ in range(3)]); true_out = raw(out(big)); one = [draw(D) for _ in range(20)]
            for w, t, f in (("in", true_in, lambda x: x), ("out", true_out, out)): k, r = [K(f(x), 10) for x in one], [raw(f(x)) for x in one]; R.append({"things, days": f"{N}, {D}", "case": case, "common move": w, "true": round(t, 1), "found, middle": round(float(np.median(k)), 1), "spread": round(float(np.std(k)), 1), "found over true": round(float(np.median(k)) / t, 3), "without the remedy": round(float(np.median(r)), 1)})
    R = pd.DataFrame(R); R.to_csv(T / "prove.csv", index=False); print(R.to_string(index=False)); print("ACCEPTED" if R["found over true"].between(.9, 1.1).all() else "NOT ACCEPTED")
def tables(): h = (O / "list_now.html").read_text(); return [re.split(r"<tr[^>]*>", t)[1:] for t in re.findall(r"<table[^>]*wikitable.*?</table>", h, re.S)]
cells = lambda r: [re.sub("<[^>]+>", "", c).replace("&amp;", "&").replace("\n", "").strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
def members():
    """today's members, and those of 1 January 2018: every dated change since then taken back (Wikipedia, "Historical components of the S&P 500", found by the crowd session)"""
    now = {c[0].replace(".", "-") for c in map(cells, tables()[0]) if len(c) > 5}; h = (O / "hist.html").read_text(); t = [x for x in re.findall(r"<table.*?</table>", h, re.S) if "emoved" in x and "eason" in x][0]; ch = []
    for r in re.split(r"<tr[^>]*>", t)[1:]:
        c = [re.sub(r"\[.*?\]", "", re.sub("<[^>]+>", "", x)).strip().replace(".", "-") for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]; d = pd.to_datetime(c[0], errors="coerce") if len(c) >= 6 else pd.NaT
        if d == d: ch.append((d, c[1], c[3]))
    old = set(now); ch = sorted((x for x in ch if x[0] >= pd.Timestamp("2018-01-01")), key=lambda x: x[0], reverse=True)
    for d, add, rem in ch: old.discard(add); old |= {rem} if rem else set()
    print(len(now), "members now;", len(ch), "dated changes since 2018 taken back;", len(old), "on 1 January 2018;", len(now & old), "in both"); return sorted(now), sorted(old)
def fetch():
    """20 things a request (few requests: the site limits them), closes corrected for splits, not for dividends; the answer is cut at 2026-08-31 before anything is done with it"""
    now, old = members(); todo = sorted({*FUNDS, *now, *old}); D = {}; f = O / "spark"; f.mkdir(exist_ok=True)
    for i in range(0, len(todo), 20):
        g = f / f"{i}.pkl"
        if not g.exists():
            for k in range(25):
                try: j = json.loads(urllib.request.urlopen(urllib.request.Request("https://query1.finance.yahoo.com/v8/finance/spark?" + urllib.parse.urlencode({"symbols": ",".join(todo[i:i + 20]), "range": "10y", "interval": "1d"}), headers={"User-Agent": "research-client"}), timeout=60).read()); break
                except urllib.error.HTTPError as e: time.sleep(12)
                except Exception: time.sleep(5 * (k + 1))
            else: print("not fetched", i, flush=True); continue
            x = {}
            for s, v in j.items():
                if v and v.get("close") and v.get("timestamp"): q = pd.Series(v["close"], pd.to_datetime(v["timestamp"], unit="s").normalize(), dtype=float); x[s] = q[~q.index.duplicated()]["2017-12-15":END]
            pd.to_pickle(x, g); time.sleep(12)
        D |= pd.read_pickle(g)
    P = pd.DataFrame({s: v for s, v in D.items() if len(v)}).sort_index(); P = P[P["SPY"].notna()]; pd.to_pickle({"close": P, "now": now, "old": old}, O / "stocks.pkl"); lost = [s for s in todo if s not in P]; print(P.shape, P.index[0], P.index[-1], "| without a price:", len(lost), "of them members now", [s for s in lost if s in now], "of January 2018", len([s for s in lost if s in old])); print("DONE")
if __name__ == "__main__" and sys.argv[1] != "read": {"prove": prove, "fetch": fetch}[sys.argv[1]]()
elif __name__ == "__main__": sys.path.insert(0, str(H)); import read; read.main()
