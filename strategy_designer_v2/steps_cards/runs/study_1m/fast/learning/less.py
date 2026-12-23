"""Trade less for the same forecast? Asked by the study session, for a version AFTER the final reading; the candidate is not replaced. 1 variant (22 in all; bar for up to 30: t 2.9).
  VENV_PYTHON less.py      -> tables/less.json, .md
 1 a reading: the candidate's trades by the gain expected at entry (just above 19 bps to large): how many, what each earned.
 2 the variant `keep`: in, stay until the expected gain the OTHER way passes 19 bps, then turn; never out after the first entry (a coin with nothing said for that hour is left). The candidate leaves when the
   expected gain only changes sign.
WRITTEN BEFORE: `keep` is better if its Sharpe is above the candidate's at 15 bps on Binance's first minute AND on Kraken's first trade after the signal. EXPECTED: about a third less traded, more risk
held, a lower Sharpe at 9.5 bps, about the same at 15 to 20: a kept position earns little once the forecast is gone (its link fades in about 6 hours) and still swings.
Why this can't leak: the same sayings as the candidate's (walk.py), fills after the close."""
import json
import numpy as np, pandas as pd
import walk as W, signals as S, fast, figures as G
def keep(gain, cost=19e-4):
    g = gain.to_numpy(); out = np.zeros_like(g); now = np.zeros(g.shape[1], "float32")
    for i in range(len(g)): x = g[i]; now = np.where(np.isnan(x), 0, np.where(np.abs(np.nan_to_num(x)) > cost, np.sign(np.nan_to_num(x)), now)); out[i] = now
    return pd.DataFrame(out, gain.index, gain.columns)
if __name__ == "__main__":
    t = pd.DataFrame({"a": [0, .001, .003, .0001, -.0001, -.003, .001, np.nan, .001]}); assert list(keep(t).a) == [0, 0, 1, 1, 1, -1, -1, 0, 0]
    X, b = S.build(fast.COINS); z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); g = (z["size"] * z["way"] * b["s"] * 2).where(b["age"] >= 2160); C = b["close"].where(b["age"] >= 2160)["2018-04-01":]; C = C.loc[:, C.notna().any()]; at = {"Binance, minute 1": G.filled(1, C), "Kraken, first trade after": G.first_trade(fast.panel("1h"))["2018-04-01":]}; P = {"the candidate": W.rule(g), "keep": keep(g)}
    out = {k: {a: G.figures(p, c) for a, c in at.items()} | {"money at work, of 100": round(100 * float(p.reindex(C.index)[list(C)].where(C.notna()).abs().stack().mean()))} for k, p in P.items()}
    F = at["Binance, minute 1"].ffill(); p = P["the candidate"].reindex(C.index)[list(C)]; R = []
    for c in C:
        v, f, e = p[c].to_numpy(), F[c].to_numpy(), g[c].reindex(C.index).to_numpy(); i = np.flatnonzero((v != 0) & (v != np.r_[0, v[:-1]]))
        ch = np.r_[np.flatnonzero(np.diff(v) != 0) + 1, len(v) - 1]
        for j in i: k = ch[np.searchsorted(ch, j, "right")] if j < ch[-1] else j; R.append((abs(e[j]) * 1e4, v[j] * (f[k] / f[j] - 1) * 1e4, k - j))
    T = pd.DataFrame(R, columns=["expected", "gain", "hours"]).dropna(); T["group"] = pd.cut(T.expected, [18.9, 22, 26, 32, 45, 1e6], labels=["19 to 22", "22 to 26", "26 to 32", "32 to 45", "over 45"]); q = T.groupby("group", observed=True).agg(n=("gain", "size"), gain=("gain", "mean"), hours=("hours", "mean")); out["by gain expected at entry"] = {k: {"of 100 trades": round(100 * v.n / len(T)), "gain before costs, bps": round(v.gain, 1), "after 19 bps": round(v.gain - 19, 1), "of 100 of the gain after costs": round(100 * v.n * (v.gain - 19) / ((T.gain - 19).sum())), "hours held": round(v.hours, 1)} for k, v in q.iterrows()}
    cols = ["9.5 bps", "t", "15 bps", "20 bps", "9.5 bps, late", "bps a dollar traded", "dollars traded a day, of the account"]; t = "| Rule | Filled at | " + " | ".join(cols) + " |\n|" + "---|" * 9 + "\n" + "\n".join(f"| {k} | {a} | " + " | ".join(str(out[k][a][c]) for c in cols) + " |" for k in P for a in at) + f"\n\nMoney at work, of 100: candidate {out['the candidate']['money at work, of 100']}, keep {out['keep']['money at work, of 100']}\n\n| Gain expected at entry, bps | " + " | ".join(next(iter(out["by gain expected at entry"].values()))) + " |\n|" + "---|" * 6 + "\n" + "\n".join(f"| {k} | " + " | ".join(map(str, v.values())) + " |" for k, v in out["by gain expected at entry"].items()) + "\n"
    (W.RES / "less.json").write_text(json.dumps(out, indent=1) + "\n"); (W.RES / "less.md").write_text(t); print(t)
