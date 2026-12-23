"""Finding 11, part 1: the 5 daily strategies held in the most windows of the replay from 2022, rebuilt from the raw joined prices with the checker's own code
(signals from the plans' words, own account: shares, cash, fee, slippage), against the study's joined/ files: position, share traded, return, each coin-day.
  VENV_PYTHON rebuild_bot.py    -> rebuild_bot.json
Then the same strategies with every trade done one hour after the close it was decided on (the 1h file's next close), to see if they live on a price they cannot have.
Why this can't leak: every signal is a rolling window ending at the bar; the position earns from the next close; days 2022-01-01 to 2026-08-31 only, as finding 11 read."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from collections import deque
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from my_judge import COINS, DATA, ROOT
J = ROOT / "strategy_designer_v2/steps_cards/runs/study_1m/joined"; W = json.loads((ROOT / "strategy_designer_v2/steps_cards/04_backtest/windows/research_2016.json").read_text())
SLIP = json.loads((ROOT / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]
S = {"fb133fa87036": ("heavy volume, low close, next day", 1), "00c90a4c0cf7": ("weekend move reversed, 2 days", 2), "88a1e6790670": ("weekend fall bought, 3 days", 3), "44a3b486f733": ("volatile down day, next day", 1), "b21271d29d7c": ("wide day, low close, choppy agitated", 1)}
def graded(x, n, least):
    m = x.abs().rolling(n, min_periods=least).mean().shift(1); return (10 * x / m).clip(-20, 20)
def streak(b):
    out, n, last = [], 0, None
    for v in b: n = n + 1 if v == last else 1; last = v; out.append(n)
    return pd.Series(out, b.index)
def forecast(name, d):
    c, h, l, v = d.close, d.high, d.low, d.volume; r = c / c.shift(1) - 1; s20 = r.rolling(20).std(); t = d.index.to_series(); monday_next = (t + t.diff()).dt.weekday == 0
    if name == "fb133fa87036": on = v / v.shift(1).rolling(20).mean() >= 2; f = graded(((h - c) / (h - l)).where(h > l, .5), 60, 20).clip(lower=0)
    if name == "00c90a4c0cf7": on = monday_next & (s20 / r.rolling(60).std() >= 1); f = -graded(r, 60, 20)
    if name == "88a1e6790670": u = s20.rolling(365).mean(); on = monday_next & (s20 / u >= 1); f = (10 * ((-graded(r / u, 385, 96)).clip(lower=0) / 10) ** 3).clip(upper=20)
    if name == "44a3b486f733": q = ((c - c.shift(1)) / c).rolling(20).std(); on = q.rolling(365).apply(lambda x: (x <= x[-1]).mean(), raw=True) >= .8; f = (-graded(r / s20, 60, 20)).clip(lower=0)
    if name == "b21271d29d7c":
        rel = (h - l) / c; q = ((c - c.shift(1)) / c).rolling(90).std(); high = q.rolling(366).apply(lambda x: (x <= x[-1]).mean(), raw=True) > .5; up = c > c.rolling(200).mean()
        on = ((c - l) / (h - l) < .5) & (rel / rel.rolling(20).mean() > 1) & (streak(up) < 20) & high & (streak(high) >= 20); f = -graded((c - h) / c * 100, 60, 20)
    return f.where(on, 0.0)
def account(f, vol, close, fill, N, slip, fee):
    """One window: own shares and cash. Position and value after the day's trade, at the day's close."""
    q, cash, pos, bets, prev, low, held_signal, out = 0.0, 1.0, 0.0, deque(maxlen=N), 0.0, 0.0, 0.0, []
    for i in range(len(f)):
        p, x = close[i], fill[i]; V = cash + q * p; a = q * p / V; g = f[i] / 10; side = np.sign(g); target = float(np.clip(g * .382099 / vol[i], -2, 2))
        if side == 0 or np.sign(prev) != side: low = 0.0          # a bet: the signal rose by 0.2 or more on its side since its lowest
        prev, size, bet = g, abs(g), 0.0
        if side and size - low >= .2 - 1e-9: bet = target * (size - low) / size; low = size
        elif side and low > 0: low = min(low, size)
        bets.append(bet); kept = sum(b for b in bets if b * a > 0)
        if a > 0 and target < a and kept: target = max(target, min(a, kept))
        if a < 0 and target > a and kept: target = min(target, max(a, kept))
        ch = target - a
        if ch and (target == 0 or abs(g - held_signal) >= .2 - 1e-6 or abs(ch) >= .2 - 1e-6):
            want = target * V / p
            def trade(dq):
                nonlocal q, cash
                if dq > 0 and q < -1e-15: cash -= dq * x * (1 + slip) / (1 - fee); q += dq
                elif dq > 0: cash -= dq * x * (1 + slip); q += dq * (1 - fee)
                else: cash += -dq * x * (1 - slip) * (1 - fee); q += dq
            if q * want <= 0 and q: trade(-q); q = 0.0
            if abs(want - q) > 0: trade(want - q)
            held_signal = g
        V = cash + q * p; out.append((q * p / V, V))
    if q:                                                         # the window ends flat, at its last close
        x = fill[-1]; cash += q * x * (1 - slip) * (1 - fee) if q > 0 else q * x * (1 + slip) / (1 - fee); out[-1] = (0.0, cash)
    return np.array(out)
def rebuild(name, late=False):
    ref = pd.read_csv(J / f"{name}.csv.gz", parse_dates=["day"]); rows = []
    for c, R in ref.groupby("coin"):
        d = pd.read_csv(DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "open", "high", "low", "close", "volume"]); d.index = pd.to_datetime(d.timestamp.str[:10]); d = d[~d.index.duplicated()][:"2026-08-31"]
        h = pd.read_csv(DATA / f"kraken_{c}_1h.csv", usecols=["timestamp", "close"]); h = pd.Series(h.close.to_numpy(), pd.to_datetime(h.timestamp)); h = h[~h.index.duplicated()]; next_hour = h.reindex(d.index + pd.Timedelta(days=1)).to_numpy()
        f = forecast(name, d).fillna(0); vol = (d.close / d.close.shift(1) - 1).rolling(60).std() * 365 ** .5; bps = SLIP["slippage_bps"].get(c, SLIP["slippage_bps"]["default"]) / 1e4
        for k in sorted(R.window.unique()):
            w = W[int(k[1:]) - 1]["test"]; m = (d.index >= w["start"]) & (d.index <= w["end"]); cl = d.close[m].to_numpy(); fl = np.where(np.isnan(next_hour[m]), cl, next_hour[m]) if late else cl
            o = account(f[m].to_numpy(), vol[m].to_numpy(), cl, fl, S[name][1], bps, SLIP["fee_bps"] / 1e4); x = pd.DataFrame(o, d.index[m], ["pos", "V"]); rc, rv = d.close[m].pct_change(), x.V.pct_change()
            x["my_turn"] = (x.pos - x.pos.shift(1) * (1 + rc) / (1 + rv)).abs(); x["my_ret"] = rv; x["my_prev"] = x.pos.shift(1); rows.append(x.iloc[1:].assign(coin=c, window=k, first=abs(o[0][0])))
    return name, ref, pd.concat(rows).rename_axis("day").reset_index()
def job(a): return rebuild(*a)
sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2)
if __name__ == "__main__":
    out = {}
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(job, [(n, late) for n in S for late in (False, True)]))
    for (n, ref, x), (_, _, z) in zip(res[::2], res[1::2]):
        j = ref.merge(x, on=["day", "coin", "window"], how="outer", indicator=True); m = j[j._merge == "both"]; bad = m[((m.ret - m.my_ret).abs() > 3e-5) | ((m.prev_pos - m.my_prev).abs() > 1e-4)]
        a, b = ref.groupby("day").ret.mean(), x.groupby("day").my_ret.mean(); L = z.groupby("day").my_ret.mean()
        out[n] = {"strategy": S[n][0], "coin-days theirs": len(ref), "mine": len(x), "matched": len(m), "held theirs, mine": [int((ref.prev_pos != 0).sum()), int((x.my_prev.abs() > 1e-9).sum())], "coin-days that differ": len(bad), "differ on coins": bad.coin.value_counts().head(5).to_dict(),
                  "largest gap: position, turn, return": [float((m[p] - m[q]).abs().max()) for p, q in (("prev_pos", "my_prev"), ("turn", "my_turn"), ("ret", "my_ret"))], "sum of returns theirs, mine": [round(float(a.sum()), 5), round(float(b.sum()), 5)], "sharpe theirs, mine, filled one hour later": [sh(a), sh(b), sh(L)], "first day of a window, position opened and its cost not counted": round(float(x.groupby(["coin", "window"])["first"].first().mean()), 4)}
        print(json.dumps(out[n], indent=1), flush=True)
        if len(bad): print(bad.sort_values("day")[["day", "coin", "window", "ret", "my_ret", "prev_pos", "my_prev", "turn", "my_turn"]].head(6).to_string())
    (J.parent / "fast/checker/rebuild_bot.json").write_text(json.dumps(out, indent=1) + "\n")
