"""Separate bets a day. Rules in RUN.md, written before.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore breadth/count.py prove | fetch | read"""
import sys, json, re, time, urllib.request, urllib.parse; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; import numpy as np, pandas as pd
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
def symbols(f):
    h = (O / f).read_text(); t = h[h.index('id="constituents"') if 'id="constituents"' in h else h.index("<table"):]; t = t[:t.index("</table>")]; s = []
    for row in t.split("<tr")[1:]:
        m = re.search(r"<td[^>]*>\s*(?:<a[^>]*>)?\s*([A-Z][A-Z.\-]{0,6})\s*(?:</a>)?", row)
        if m: s.append(m[1].replace(".", "-"))
    return sorted(set(s))
def fetch():
    now = symbols("list_now.html"); old = symbols("list_2018.html") if (O / "list_2018.html").exists() else []; print(len(now), "members now;", len(old), "in January 2018;", len(set(now) & set(old)), "in both"); a, z = (int(pd.Timestamp(x).timestamp()) for x in ("2017-12-15", "2026-09-01"))
    def one(s):
        for i in range(5):
            try: j = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://query2.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(s)}?period1={a}&period2={z}&interval=1d", headers={"User-Agent": "research-client"}), timeout=40).read())["chart"]["result"][0]; q = j["indicators"]; v = q.get("adjclose", [{}])[0].get("adjclose") or q["quote"][0]["close"]; return s, pd.Series(v, pd.to_datetime(j["timestamp"], unit="s").normalize(), dtype=float), j["meta"].get("longName", "")
            except urllib.error.HTTPError as e:
                if e.code in (400, 404): return s, None, "not found"
                time.sleep(3 * 2 ** i)
            except Exception: time.sleep(2 ** i)
        return s, None, "failed"
    with ThreadPoolExecutor(4) as ex: G = list(ex.map(one, sorted(set(now) | set(old) | set(FUNDS))))
    P = pd.DataFrame({s: v[~v.index.duplicated()] for s, v, _ in G if v is not None}).sort_index()[:END]; pd.to_pickle({"close": P, "now": now, "old": old, "missing": {s: m for s, v, m in G if v is None}}, O / "stocks.pkl"); print(P.shape, P.index[0], P.index[-1], "missing", {s: m for s, v, m in G if v is None})
if __name__ == "__main__" and sys.argv[1] != "read": {"prove": prove, "fetch": fetch}[sys.argv[1]]()
elif __name__ == "__main__": import read; read.main()
