"""Lead 4: do fewer, larger trades pay? The bot follows its net target on each coin; here it leaves the position alone until it is off by more
than b x the coin's usual target (the average absolute target so far), then trades to the target.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/buffer.py
Rules, written before the result (2026-12-23): the replay without hindsight, net position per coin at each daily close x the coin's next daily
return (spot), 9.5 bps a trade, funding; b in {0, 0.1, 0.25, 0.5} (3 variants beside today's 0). Chosen on days to 2021-12-31 (the best Sharpe);
judged on 2022-01-01 to 2026-08-31: kept only if its Sharpe there is higher too. Every line at a 20 % worst fall over all its days.
Not seen: trades inside a day (hourly strategies count by their position at the close).
Why this can't leak: the usual target and the decision use closes up to the day; the return is the next day's."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cap, cross_section as cs
x = cap.frame("replay"); P = x.p.unstack("coin"); f = pd.Series(x.f.to_numpy(), index=x.index).unstack("coin")
C = {}
for c in P.columns:
    d = pd.read_csv(cs.LOCAL / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"]); d.index = pd.to_datetime(d.timestamp.str[:10]); C[c] = d.close[~d.index.duplicated()]
r = pd.DataFrame(C).asfreq("D").pct_change(fill_method=None).reindex(P.index)
have = P.notna(); n = have.sum(axis=1); T = P.fillna(0).to_numpy()       # P at row d: the target set at d-1's close, earning day d
def play(b):
    usual = pd.DataFrame(np.abs(T)).expanding().mean().shift(1).fillna(0).to_numpy(); H = np.zeros_like(T); h = np.zeros(T.shape[1]); R = r.fillna(0).to_numpy(); tr = np.zeros_like(T)
    for i in range(len(T)):
        go = (np.abs(T[i] - h) > b * usual[i]) | ((T[i] == 0) & (h != 0)) ; new = np.where(go, T[i], h); tr[i] = np.abs(new - h); H[i] = new; h = new * (1 + R[i])
    g = pd.DataFrame(H * R - H * f.fillna(0).to_numpy() - tr * 9.5e-4, index=P.index).sum(axis=1) / n
    return g, float((tr.sum(axis=1) / n.to_numpy()).mean())
if __name__ == "__main__":
    out = {"summed over strategies": round(float((x.t / x.n).groupby(level="day").sum().mean()), 4)}
    for b in (0, .1, .25, .5):
        g, t = play(b); k = cap.at20(lambda s: g * s); sh = lambda z: round(float(z.mean() / z.std() * 365 ** .5), 2)
        out[f"b={b}"] = {"traded a day": round(t, 4), "sharpe to 2021": sh(g[:"2021"]), "sharpe from 2022": sh(g["2022":])} | {a: float(v) for a, v in cap.show(g * k).items()}
    for a, v in out.items(): print(a, v)
    (HERE / "buffer.json").write_text(json.dumps(out, indent=1) + "\n")
