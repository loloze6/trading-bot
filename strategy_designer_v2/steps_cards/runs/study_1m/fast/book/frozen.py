"""Rule 2 of direction 29, as written, read ONCE on 2025-01 to 2026-08, before anything else of those years is looked at (asked by the study session, 2026-12-24).   VENV_PYTHON frozen.py same | read   -> frozen.json
THE RULE, unchanged (depth/rules.py "2 market 120h"): every coin the same position, -z/2 within 1, z = the average of the coins' unusual buyers' money within 1 %, over its own 30-day deviation; held as the average of the last 120 hourly decisions. 9.5 bps a side, funding, price a minute later.
same: the new files give the same rule on 2023-24 as the first ones (link 1.000, Sharpe 1.16 and 1.35 by year). 2025 on is cut off before anything is computed.
read: refuses to run twice.
WRITTEN BEFORE: on 2023-24 Sharpe 1.26, t 1.73. My guess of the truth: 0.5 (the best-looking of 12 is flattered, 2024 was weaker inside, no reason found). 20 months leave an error of 0.77 on a Sharpe: if the truth is 0.5 it comes out above 0 about 74 times in 100, above 1 about 26.
STANDS (rule 18's own marks): Sharpe 1.0 or more over 2025-26 on Binance and on Kraken, above 0 one hour late and without its 20 best days. Between 0 and 1: says nothing either way. Under 0: sunk as a rule; the facts under it are dug all the same."""
import json, sys
from common import *
def pieces(I, at, after, end):
    p = R.rules(I[:end], at[:end])["2 market 120h"]; p = p.set_axis(p.index - R.hour); B = R.px_binance(at[:end], after[:end]) | {"read": "2023 on, observed"}; K = fast.panel("1h", observe=True); K = {k: v[:end] if isinstance(v, pd.DataFrame) else v for k, v in K.items()} | {"from": R.START}; return p, B, K
def same():
    I = imbalance()[1][:"2024-12-31"]; at, after = (x[:"2024-12-31"] for x in prices()); a0, b0, I0 = R.M.load(); print("largest gap in I", float((I - I0[1]).abs().max().max()), "| cells in one only", int((I.notna() != I0[1].notna()).sum().sum()), "| prices, gap", float((at / a0 - 1).abs().max().max()), float((after / b0 - 1).abs().max().max()))
    p, B, _ = pieces(I, at, after, "2024-12-31"); d = R.daily(p, B); print({y: fast.sh(d[str(y)]) for y in (2023, 2024)}, fast.sh(d))
def read():
    f = HERE / "frozen.json"; assert not f.exists(), "already read"; I = imbalance()[1]; at, after = prices(); p, B, K = pieces(I, at, after, "2026-08-31"); d, k, l, c = R.daily(p, B), R.daily(p, K), R.daily(p, B, delay=1), R.daily(p, B, 15e-4); h, r, g, co, fu, t, n = fast.run(p, B); mk = R.daily(B["close"].notna() * 1.0, B, 0); o = {}
    for w, s in {"2023": slice("2023", "2023"), "2024": slice("2024", "2024"), "2025": slice("2025", "2025"), "2026 to August": slice("2026", "2026"), "2025-01 to 2026-08": slice("2025", "2026")}.items():
        x = d[s]; best = x.drop(x.nlargest(20).index); tr = float((t[s].sum(axis=1) / n[s]).sum() / len(x)); o[w] = {"Sharpe": fast.sh(x), "t": round(float(x.mean() / x.std() * len(x) ** .5), 2), "Kraken": fast.sh(k[s]), "one hour late": fast.sh(l[s]), "at 15 bps": fast.sh(c[s]), "without its 20 best days": fast.sh(best), "net bps a day": round(1e4 * float(x.mean()), 1), "dollars traded a day, of the account": round(tr, 2), "net bps a dollar traded": round(1e4 * float(x.mean()) / tr, 1), "average position": round(float((h[s].sum(axis=1) / n[s]).mean()), 2), "the average coin held, bps a day": round(1e4 * float(mk[s].mean()), 1), "link with it": round(float(x.corr(mk[s])), 2)}
    q = o["2025-01 to 2026-08"]; o["verdict"] = "STANDS" if q["Sharpe"] >= 1 and q["Kraken"] >= 1 and q["one hour late"] > 0 and q["without its 20 best days"] > 0 else "SUNK as a rule" if q["Sharpe"] < 0 else "says nothing either way"; f.write_text(json.dumps(o, indent=0) + "\n"); print(pd.DataFrame({k: v for k, v in o.items() if k != "verdict"}).to_string(), "\n", o["verdict"])
if __name__ == "__main__": {"same": same, "read": read}[sys.argv[1]]()
