"""First batch: 15 known errors of people, each turned into ONE rule with its direction written before any result (2026-12-24).
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/crowd.py NAME ... | all | test
Usual swing s = the coin's hourly swing over the past 720 hours; a move over N hours is "k swings" when it is k x s x sqrt(N). "Usual" volume = its past 720-hour mean.
Hourly rules hold 24 hours after the last signal, full size, on the coin concerned; ranked rules are half long half short, new ranks each day, averaged over 5 days.
 name       the error, who makes it, what we bet
 panic      fear: holders sell at any price. The coin fell 3 swings in 4 h on 3 x its usual dollars -> BUY, 24 h
 euphoria   greed: buyers chase. Rose 3 swings in 4 h on 3 x its usual dollars -> SELL, 24 h
 all_panic  the same fear for the whole market: the average coin fell 3 of ITS swings in 4 h -> BUY every coin, 24 h
 laggard    slow attention: people watch BTC first. Coin's 4-h move is 3 swings (of that gap) away from BTC's -> bet the gap closes, 24 h, both ways
 thin       a move without a crowd: 2 swings in 4 h on less than 0.7 x its usual dollars -> AGAINST the move, 24 h
 weekend    a thin crowd pushes too far: move Friday 21:00 to Sunday 21:00 UTC of over 1 swing -> AGAINST, Sunday 21:00 to Monday 21:00
 small      small traders come late: average trade over 24 h under 0.8 x its usual size and price moved 1.5 swings in 24 h -> AGAINST the move, 24 h
 hurry      impatience: share bought in a hurry over 24 h is 2 swings from its past 720 h -> AGAINST the hurried side, 24 h
 noticed    attention: trades over 24 h at 3 x usual and price up 2 swings in 24 h -> SELL, 72 h
 looked_up  attention: encyclopedia views at 3 x their past 28-day median and price up on the 3 days -> SELL, 3 days (8 coins, daily)
 anchor     anchoring: buyers balk near the past high, good news is priced late. Rank by close / highest close of 180 days, LONG the nearest (daily)
 winners    winners sold too early, losers kept: the coin with the largest gain over its holders' cost (90-day average price paid) is held back -> LONG it, SHORT the largest loss (daily, ranked)
 lottery    love of long shots: rank by the mean of the 3 best days of the last 28 -> SHORT the highest, LONG the lowest (daily)
 crowded    longs pay to stay in: rank by funding of the last 3 days -> SHORT the most paid, LONG the least (daily, from 2020)
 fear       the crowd's mood index at 20 or less -> BUY every coin; at 80 or more -> SELL every coin (daily, from 2018-02)
SECOND BATCH, 5 rules, written after reading the first (so chosen on the same days: 20 variants now, t at least 2.9). What the first showed: after a panic prices came back up, and after a rush of
buyers they went ON up; attention, whatever the way of the move, was followed by a rise. Known in theory: a coin that catches the eye is bought, since most people can buy and few can sell short.
 excited      the coin moved 3 swings in 4 h EITHER way on 3 x its usual dollars -> BUY, 24 h
 excited_rel  the same, and SELL the average of all coins for the same money: is it more than a rising market?
 seen         trades over 24 h at 3 x usual, whatever the price did -> BUY, 24 h
 panic_over   fear ends: a market panic (all_panic) in the last 24 h, then the first hour the average coin rises by 1 of its hourly swings -> BUY every coin, 24 h
 panic_worst  fear is blind: in a market panic, LONG the coins that fell most against their own swing, SHORT those that fell least, 24 h (ranked, no direction of the market)
A rule that passes must also beat its own trades at random times (timing.py) and hold on Binance's closes on the same days.
THE BAR (BRIEFS.md rule 4), after costs, to 2021: 15 variants in the first batch, so t at least 2.9; still earns one bar late; Sharpe above 0 in 3 of the 4 years 2018 to 2021. Hourly ones that pass are
read again on Binance's own closes. A rule that fails is not tried the other way round (that would be a new variant, and is counted if ever done).
Why this can't leak: every rule reads bars closed by the decision; fast.judge earns from the next bar. Views of day D come out 2 to 4 h after D: read at the close of D + 1. The mood dated D comes
out about 00:00 of D: read at the close of D. Funding of day D is settled by its close. `test` recomputes every rule on data cut at 3 dates: positions before the cut must not change."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import fast
HOURLY = ["panic", "euphoria", "all_panic", "laggard", "thin", "weekend", "small", "hurry", "noticed", "excited", "excited_rel", "seen", "panic_over", "panic_worst"]; DAILY = ["looked_up", "anchor", "winners", "lottery", "crowded", "fear"]
def extra(end=None):
    h = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "hours.pkl"); return h[:end] if end is not None else h
def hold(e, n): return e.replace(0, np.nan).ffill(limit=n - 1).fillna(0)
def usual(x): return x.rolling(720, min_periods=480).mean()
def ranked(x, px):
    x = x.where(px["close"].notna()); n = x.notna().sum(axis=1); w = x.rank(axis=1); w = w.sub(w.mean(axis=1), axis=0); w = w.div(w.abs().max(axis=1).replace(0, np.nan), axis=0); return w.where(n >= 4, 0).fillna(0).rolling(5, min_periods=1).mean()
def signal(name, px, X=None):
    C = px["close"].ffill(limit=24); lr = np.log(C).diff(); s = lr.rolling(720, min_periods=480).std(); mv = lambda n: np.log(C / C.shift(n)); z = lambda n: mv(n) / (s * n ** .5)
    if name in HOURLY:
        g = lambda k: X[k].reindex(index=C.index, columns=C.columns); V = g("value"); v4 = V.rolling(4).mean() / usual(V)
    if name == "panic": return hold(((z(4) <= -3) & (v4 >= 3)) * 1.0, 24)
    if name == "euphoria": return hold(((z(4) >= 3) & (v4 >= 3)) * -1.0, 24)
    if name == "all_panic":
        m = lr.mean(axis=1); e = (m.rolling(4).sum() / (m.rolling(720, min_periods=480).std() * 2) <= -3) * 1.0; return hold(pd.DataFrame({c: e for c in C}).where(C.notna(), 0), 24)
    if name in ("excited", "excited_rel"):
        e = hold(((z(4).abs() >= 3) & (v4 >= 3)) * 1.0, 24)
        if name == "excited": return e
        on = C.notna(); return (e - on.mul(e.sum(axis=1) / on.sum(axis=1).replace(0, np.nan), axis=0)).fillna(0).clip(-1, 1)
    if name == "seen": T = g("trades"); return hold((T.rolling(24).mean() / usual(T) >= 3) * 1.0, 24)
    if name in ("panic_over", "panic_worst"):
        m = lr.mean(axis=1); sd = m.rolling(720, min_periods=480).std(); e = m.rolling(4).sum() / (sd * 2) <= -3
        if name == "panic_worst":
            k = -z(4).where(e, np.nan).where(C.notna()); n = k.notna().sum(axis=1); w = k.rank(axis=1); w = w.sub(w.mean(axis=1), axis=0); w = w.div(w.abs().max(axis=1).replace(0, np.nan), axis=0)
            return w.where((n >= 4), np.nan).ffill(limit=23).fillna(0)
        near = e.astype(float).rolling(24, min_periods=1).max() > 0; up = m >= sd; go = near & up; go = go & ~(up & near).shift(1).rolling(23, min_periods=1).max().fillna(0).astype(bool)
        e2 = hold(pd.DataFrame({c: go * 1.0 for c in C}).where(C.notna(), 0), 24); return e2
    if name == "laggard":
        d = lr.sub(lr["BTC"], axis=0); k = d.rolling(4).sum() / (d.rolling(720, min_periods=480).std() * 2); return hold((k.abs() >= 3) * -np.sign(k.fillna(0)), 24)
    if name == "thin": return hold(((z(4).abs() >= 2) & (v4 < .7)) * -np.sign(z(4).fillna(0)), 24)
    if name == "weekend":
        at = (C.index.dayofweek == 6) & (C.index.hour == 20); k = z(48); e = ((k.abs() >= 1) * -np.sign(k.fillna(0))).mul(at * 1.0, axis=0); return hold(e, 24)     # the bar of 20:00 closes at 21:00
    if name == "small":
        T = g("trades"); a = (V.rolling(24).sum() / T.rolling(24).sum()) / (V.rolling(720, min_periods=480).sum() / T.rolling(720, min_periods=480).sum()); return hold(((a < .8) & (z(24).abs() >= 1.5)) * -np.sign(z(24).fillna(0)), 24)
    if name == "hurry":
        b = g("bought").rolling(24).sum() / V.rolling(24).sum(); k = (b - usual(b)) / b.rolling(720, min_periods=480).std(); return hold((k.abs() >= 2) * -np.sign(k.fillna(0)), 24)
    if name == "noticed": T = g("trades"); return hold(((T.rolling(24).mean() / usual(T) >= 3) & (z(24) >= 2)) * -1.0, 72)
    if name == "looked_up":
        W = {}
        for c in C:
            f = fast.cs.LOCAL / f"wikipedia_{c}USD_views_1d.csv"
            if f.exists(): d = pd.read_csv(f); W[c] = pd.Series(d.wiki_views.astype(float).to_numpy(), index=pd.to_datetime(d["date"]))
        W = pd.DataFrame(W).reindex(C.index).shift(1); return hold(((W / W.shift(1).rolling(28, min_periods=20).median() >= 3) & (mv(3)[W.columns] > 0)) * -1.0, 3).reindex(columns=C.columns).fillna(0)
    if name == "anchor": return ranked(C / C.rolling(180, min_periods=60).max(), px)
    if name == "winners": q = px["volume"].fillna(0); return ranked(C / ((C * q).rolling(90, min_periods=60).sum() / q.rolling(90, min_periods=60).sum()) - 1, px)
    if name == "lottery": r = lr.to_numpy(); w = np.lib.stride_tricks.sliding_window_view(r, 28, axis=0); m = np.sort(w, axis=2)[:, :, -3:].mean(axis=2); return ranked(-pd.DataFrame(np.vstack([np.full((27, r.shape[1]), np.nan), m]), C.index, C.columns), px)
    if name == "crowded": F = fast.cs.funding(C.index.rename(None), list(C.columns)); return ranked(-F.rolling(3).mean(), px)
    if name == "fear":
        d = pd.read_csv(fast.cs.LOCAL / "fear_greed_daily.csv"); f = pd.Series(d.fear_greed.astype(float).to_numpy(), index=pd.to_datetime(d.timestamp)).reindex(C.index); e = (f <= 20) * 1.0 - (f >= 80) * 1.0; return pd.DataFrame({c: e for c in C})
def one(n):
    h = n in HOURLY; px = fast.panel("1h" if h else "1d"); return n, fast.judge(signal(n, px, extra() if h else None), px, f"crowd_{n}", save=False, verbose=False)
def line(n, r):
    if "as decided" not in r: return f"{n:10s} no trade"
    a, b = r["as decided"], r.get("1 bar late", {}); y = a["sharpe by year"]
    return f"{n:10s} t {a['t']:6} sharpe {a['sharpe']:6} before costs {a['sharpe before costs']:6} late {b.get('sharpe')} | right {a['right, of 100']} big {a['right on the 20 % largest']} | bps a trade {a['gain a trade before costs, bps of its size']} net {a['after costs']} L/S {a['longs, shorts: after costs, bps']} | trades/day {a['trades a day']} | years {y} | filled {a['at the maker cost, ONLY IF FILLED']['sharpe']} | bot {a.get('beside the bot')}"
if __name__ == "__main__":
    if sys.argv[1] == "test":
        P = {b: fast.panel(b) for b in ("1h", "1d")}; X = extra()
        for n in HOURLY + DAILY:
            px = P["1h" if n in HOURLY else "1d"]; full = signal(n, px, X)
            for cut in ("2019-03-06 13:00", "2020-03-12 23:00", "2021-05-16 20:00"):
                t = pd.Timestamp(cut); q = {k: v[:t] if isinstance(v, pd.DataFrame) else v for k, v in px.items()}; s = signal(n, q, X[:t]); assert np.allclose(s, full[:t][s.columns], atol=1e-9), (n, cut)
            print(n, "same positions when later bars are cut; share of coin-hours or days in position", round(float((full != 0).sum().sum() / px["close"].notna().sum().sum()), 4))
    else:
        names = HOURLY + DAILY if sys.argv[1] == "all" else sys.argv[1:]; f = HERE / "crowd.json"; out = json.loads(f.read_text()) if f.exists() else {}
        with ProcessPoolExecutor(4) as ex:
            for n, r in ex.map(one, names): out[n] = r; print(line(n, r), flush=True)
        f.write_text(json.dumps(out, indent=1) + "\n")
