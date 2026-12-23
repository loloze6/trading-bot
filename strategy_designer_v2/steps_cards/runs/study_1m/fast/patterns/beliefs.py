"""Popular trading beliefs, each turned into ONE exact rule, read both ways (direction 4, part A). Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore patterns/beliefs.py test | count | run | table

COMMON WORDS (the same for every rule, at every scale; a bar is 1 h, 4 h or 1 day)
- S, the usual swing: the average true range of the last 50 bars of the coin. Every distance is counted in S, so one rule serves every scale and coin.
- A turn: a highest close is confirmed as a top once a later close is 3 S under it; a lowest close as a bottom once a close is 3 S above it. A turn is used only
  from the bar that confirms it. "The last turns" are the confirmed ones; a figure is watched from its last turn's confirmation until the next one is confirmed.
- "About equal": within 1 S. "After a fall": the 5 bars before moved by 2 S or more down (a rise: up).
- A signal at a bar's close takes a position of 1 (long) or -1 (short) for HOLD bars (20 for figures, levels, indicators; 5 for candles); a newer signal replaces it.
  A "state" rule holds as long as its condition. Each rule has its two sides (top: short, bottom: long) in one variant.
THE RULES (scales) - "believed": the way the belief says; the opposite way is the same position with its sign changed, a variant of its own.
 double        two tops about equal, the bottom before the first lower than the one between; close under the bottom between them: short. Mirror: long. (1h 4h 1d)
 shoulders     three tops, the middle one 1 S or more above both, the outer two within 2 S; close under the line through the two bottoms: short. Mirror. (1h 4h 1d)
 triangle      last four turns: second top not above the first, second bottom not under the first; close beyond the line of the tops: long, of the bottoms: short. (1h 4h 1d)
 flag          a move of 5 S or more in 10 bars, then 10 bars whose closes stay within half of that move; close beyond them in the move's direction: follow. (1h 4h 1d)
 breakout      close above the highest close of the 20 bars before: long; under the lowest: short. (1h 4h; daily already tested)
 breakout_vol  the same with a volume at least twice the 20 bars' average. (1h 4h 1d)
 support       among the last 6 confirmed bottoms, two within 1 S = a support (their average); price comes from above, touches it within 0.5 S, closes above: long.
               Mirror on tops: short. (1h 4h; daily already tested)
 fib382 fib500 fib618   after a leg of 8 S or more between two turns, the first close that has given back 38.2, 50, 61.8 % of it (and at most 10 points more): with the leg. (1h 4h 1d)
 hammer        after a fall, range of 1 S or more, lower shadow at least twice the body, upper shadow at most 30 % of the range: long. Mirror (shooting star): short. (1h 4h 1d)
 engulfing     after a fall, a rising body of 0.5 S or more that covers the falling body before it: long. Mirror. (1h 4h 1d)
 doji          range of 1 S or more, body at most 10 % of it, after a fall: long; after a rise: short. (1h 4h; daily already tested)
 soldiers      three rising bars in a row, bodies of 0.5 S or more, each closing higher: long. Three falling: short. (1h 4h 1d)
 inside        a bar inside the one before, then a close beyond that larger bar: follow it. (1h 4h 1d)
 golden        average of 50 closes above that of 200: long, else short; a state. (1h 4h; daily already tested)
 rsi           RSI(14) above 70: short until it is under 50; under 30: long until above 50. (1h 4h 1d)
 rsi_div       a confirmed top above the one before with a lower RSI at it: short; a bottom under the one before with a higher RSI: long. (1h 4h 1d)
 macd          MACD (12, 26) above its 9-bar signal: long, else short; a state. (1h 4h 1d)
 bollinger     close under the 20-bar average minus 2 deviations: long until the average; above plus 2: short. (1h 4h 1d)
 squeeze       that band the narrowest of 100 bars within the last 5 bars, close outside it: follow. (1h 4h; daily already tested)
 round_stop    round prices: multiples of half the leading power of ten (BTC at 43,000: 5,000; at 9,500: 500). Price comes within 0.25 S of one, or passes it inside the bar, and closes
               back on its side: away from it. (1h 4h 1d)
 round_cross   close on the other side of a round price: follow. (1h 4h 1d)
 rotation      bitcoin rose 2 usual 20-bar moves or more over 20 bars and the coin rose less than 1: long the coin (money goes to the small ones next). Mirror. (1h 4h 1d)
 cme_gap       bitcoin only: price when the regulated futures reopen (Sunday 17:00 Chicago) against their close (Friday 16:00), from 2017-12-18; a gap of 1 S or more: toward
               Friday's price until it is touched, at most to the next Friday's close. The prices are the spot's at those hours. (1h)
 Calendar, daily bars, all coins alike: turn_month (long the last day of a month and the first three) - tuesday (after a falling Monday, long Tuesday) - moon (long from new to full moon, short from
 full to new) - alt_season (75 % of the coins beat bitcoin over 90 days, at least 5 coins: long them all, short bitcoin; under 25 %: the reverse) - months (short September, long October) -
 may (short May to October, long the rest) - christmas (long 25 December to 1 January and the day after) - friday13 (short that day) - halving (long 18 months after a halving, short the
 12 next) - news (buy the rumour, sell the news: a coin's planned network change or halving, long the 10 days before, short the 10 after; the dates are below).
TOO FEW CASES: a belief with under 20 separate moments to 2021 is shown, "too few to tell", and can be no candidate, whatever its figure.
THE BAR: see count: beliefs both ways + the machine's variants (shapes.py) are under 300, so t of 3.6 after costs, still earning one bar late, Sharpe above 0 in 3 of the 4 years 2018-2021.
THE ANSWER for each belief, both ways read: "works" / "the opposite works" = the bar is passed; "there, the fee eats it" = it fails the bar but its timing alone has |t| of 3.6 or more
before costs and the same sign one bar late; "bounce" = the same, gone one bar late; "nothing" = the rest. TIMING t (before costs) = the position minus the coin's average position, so that the
years' rise of all coins is not counted as a merit: that average is read on all days to 2021, it describes and never trades.
A winner at 1h or 4h is then checked on Binance's own spot candles, same rule, nothing changed; it must pass the bar there too.
EXPECTED: most show nothing; reversal rules (rsi, bollinger, hammer, round_stop) gain before costs at 1h (finding 27) and fail on the fee; follow rules (breakout, golden) earn at 4h to 1d.
NOT TESTED, no exact rule agreed among those who use them: Elliott waves, cup and handle, wedges, Gann, harmonic figures.
Why this can't leak: everything at bar t is computed from bars up to t (test: cutting the later bars changes no earlier position); calendar dates and planned changes are known ahead; fast.judge
trades from the next bar; panel() stops at 2021-12-31."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import numpy as np, pandas as pd, fast
A3, A2 = ("1h", "4h", "1d"), ("1h", "4h")
SCALES = dict(double=A3, shoulders=A3, triangle=A3, flag=A3, breakout=A2, breakout_vol=A3, support=A2, fib382=A3, fib500=A3, fib618=A3, hammer=A3, engulfing=A3, doji=A2, soldiers=A3, inside=A3,
              golden=A2, rsi=A3, rsi_div=A3, macd=A3, bollinger=A3, squeeze=A2, round_stop=A3, round_cross=A3, rotation=A3, cme_gap=("1h",), turn_month=("1d",), tuesday=("1d",), moon=("1d",), alt_season=("1d",),
              months=("1d",), may=("1d",), christmas=("1d",), friday13=("1d",), halving=("1d",), news=("1d",))
HOLD = {k: 5 for k in ("hammer", "engulfing", "doji", "soldiers", "inside")}
MACHINE = 9     # shapes.py
HALVING = {"BTC": ["2016-07-09", "2020-05-11"]}
NEWS = {"BTC": HALVING["BTC"], "LTC": ["2019-08-05"], "BCH": ["2018-05-15", "2018-11-15", "2019-05-15", "2019-11-15", "2020-04-08", "2020-05-15", "2020-11-15"],
        "ETH": ["2016-03-14", "2017-10-16", "2019-02-28", "2019-12-08", "2020-01-02", "2020-12-01", "2021-04-15", "2021-08-05", "2021-10-27", "2021-12-09"]}   # ethereum.org's fork list; BCH: 15 May and 15 November by rule
# ---------- one coin's bars, as arrays ----------
def roll(x, n, f): return getattr(pd.Series(x).rolling(n, min_periods=n), f)().values
def bars(px, c):
    d = pd.DataFrame({k: px[k][c] for k in ("open", "high", "low", "close", "volume")}).dropna(subset=["close"]); b = {k: d[k].values.astype(float) for k in d}; b["i"] = d.index
    pc = np.r_[np.nan, b["close"][:-1]]; tr = np.fmax(b["high"], pc) - np.fmin(b["low"], pc); b["S"] = roll(tr, 50, "mean"); return b
def turns(b):
    """[(bar that confirms, bar of the turn, price, +1 top / -1 bottom)] in time order"""
    C, S = b["close"], b["S"]; out = []; way = 0; hi = lo = None
    for t in range(len(C)):
        if not S[t] > 0: continue
        if hi is None: hi = lo = t
        if C[t] > C[hi]: hi = t
        if C[t] < C[lo]: lo = t
        if way >= 0 and C[t] < C[hi] - 3 * S[t]: out.append((t, hi, C[hi], 1)); way = -1; lo = t; hi = t
        elif way <= 0 and C[t] > C[lo] + 3 * S[t]: out.append((t, lo, C[lo], -1)); way = 1; hi = t; lo = t
    return out
def watch(b, T):
    """each turn with the stretch of bars it is watched on: from its confirmation to the bar before the next one's"""
    for k, x in enumerate(T): yield k, x[0], (T[k + 1][0] if k + 1 < len(T) else len(b["close"]))
def hold(sig, n):
    """signals (+1, -1, 0) to positions: each lasts n bars, a newer one replaces it"""
    s = pd.Series(np.where(sig == 0, np.nan, sig)).ffill(limit=n - 1); return s.fillna(0).values
def until(enter_long, exit_long, enter_short, exit_short):
    p = np.zeros(len(enter_long)); s = 0
    for t in range(len(p)):
        if s > 0 and exit_long[t] or s < 0 and exit_short[t]: s = 0
        if enter_long[t]: s = 1
        elif enter_short[t]: s = -1
        p[t] = s
    return p
def rsi14(C):
    d = np.diff(C, prepend=C[0]); a = lambda x: pd.Series(x).ewm(alpha=1 / 14, adjust=False).mean().values; u, v = a(np.maximum(d, 0)), a(np.maximum(-d, 0))
    r = 100 * u / np.where(u + v > 0, u + v, np.nan); r[:100] = np.nan; return r
# ---------- figures made of turns ----------
def f_double(b):
    C, S, T = b["close"], b["S"], turns(b); s = np.zeros(len(C))
    for k, a, z in watch(b, T):
        if k < 3: continue
        w = T[k][3]; p0, p1, p2, p3 = (x[2] * w for x in T[k - 3:k + 1]); tol = S[T[k][0]]
        if abs(p3 - p1) <= tol and p0 < p2:
            h = np.flatnonzero(C[a:z] * w < p2)
            if len(h): s[a + h[0]] = -w
    return s
def f_shoulders(b):
    C, S, T = b["close"], b["S"], turns(b); s = np.zeros(len(C))
    for k, a, z in watch(b, T):
        if k < 4: continue
        w = T[k][3]; h1, l1, h2, l2, h3 = (x[2] * w for x in T[k - 4:k + 1]); tol = S[a]
        if h2 >= h1 + tol and h2 >= h3 + tol and abs(h1 - h3) <= 2 * tol:
            i1, i2 = T[k - 3][1], T[k - 1][1]; line = l1 + (l2 - l1) / (i2 - i1) * (np.arange(a, z) - i1); h = np.flatnonzero(C[a:z] * w < line)
            if len(h): s[a + h[0]] = -w
    return s
def f_triangle(b):
    C, T = b["close"], turns(b); s = np.zeros(len(C))
    for k, a, z in watch(b, T):
        if k < 3: continue
        q = T[k - 3:k + 1]; H, L = [x for x in q if x[3] > 0], [x for x in q if x[3] < 0]
        if H[1][2] <= H[0][2] and L[1][2] >= L[0][2]:
            x = np.arange(a, z); ln = lambda p: p[0][2] + (p[1][2] - p[0][2]) / (p[1][1] - p[0][1]) * (x - p[0][1]); up, dn = C[a:z] > ln(H), C[a:z] < ln(L); h = np.flatnonzero(up | dn)
            if len(h) and up[h[0]] != dn[h[0]]: s[a + h[0]] = 1 if up[h[0]] else -1
    return s
def f_support(b):
    C, S, T = b["close"], b["S"], turns(b); s = np.zeros(len(C))
    for k, a, z in watch(b, T):
        for w, near in ((1, b["low"]), (-1, b["high"])):      # w = 1: bottoms, a support
            P = [x[2] for x in T[:k + 1] if x[3] == -w][-6:]
            for i, p in enumerate(P):
                m = [q for q in P[:i] if abs(q - p) <= S[a]]
                if not m: continue
                L = np.mean(m + [p]); t = np.arange(max(a, 1), z); g = S[t] * .5
                h = (w * (C[t - 1] - L) > g) & (w * (near[t] - L) <= g) & (w * (C[t] - L) > 0); s[t[h]] = w
    return s
def f_fib(level):
    def f(b):
        C, S, T = b["close"], b["S"], turns(b); s = np.zeros(len(C))
        for k, a, z in watch(b, T):
            if k < 1: continue
            w = T[k][3]; leg = (T[k][2] - T[k - 1][2]) * w
            if leg >= 8 * S[a]:
                back = (T[k][2] - C[a:z]) * w / leg; h = np.flatnonzero(back >= level)
                if len(h) and back[h[0]] <= level + .1: s[a + h[0]] = w
        return s
    return f
def f_rsi_div(b):
    C, T, R = b["close"], turns(b), rsi14(b["close"]); s = np.zeros(len(C))
    for k in range(2, len(T)):
        t, i, p, w = T[k]; _, i0, p0, _ = T[k - 2]
        if p * w > p0 * w and R[i] * w < R[i0] * w: s[t] = -w
    return s
# ---------- candles ----------
def before(b):
    C = b["close"]; m = np.full(len(C), np.nan); m[6:] = C[5:-1] - C[:-6]; return m / b["S"]      # the 5 bars before this one, in S
def f_hammer(b):
    O, H, L, C, S = (b[k] for k in ("open", "high", "low", "close", "S")); body = abs(C - O); up, dn = H - np.maximum(O, C), np.minimum(O, C) - L; R = H - L; m = before(b)
    return np.where((R >= S) & (m <= -2) & (dn >= 2 * body) & (up <= .3 * R), 1, np.where((R >= S) & (m >= 2) & (up >= 2 * body) & (dn <= .3 * R), -1, 0))
def f_engulfing(b):
    O, C, S = b["open"], b["close"], b["S"]; o, c = np.r_[np.nan, O[:-1]], np.r_[np.nan, C[:-1]]; m = before(b)
    return np.where((m <= -2) & (c < o) & (C - O >= .5 * S) & (O <= c) & (C >= o), 1, np.where((m >= 2) & (c > o) & (O - C >= .5 * S) & (O >= c) & (C <= o), -1, 0))
def f_doji(b):
    R = b["high"] - b["low"]; m = before(b); x = (R >= b["S"]) & (abs(b["close"] - b["open"]) <= .1 * R); return np.where(x & (m <= -2), 1, np.where(x & (m >= 2), -1, 0))
def f_soldiers(b):
    d = (b["close"] - b["open"]) / b["S"]; e = np.diff(b["close"], prepend=np.nan); r3 = lambda x: pd.Series(x).rolling(3).sum().values == 3
    return np.where(r3((d >= .5) & (e > 0)), 1, np.where(r3((d <= -.5) & (e < 0)), -1, 0))
def f_inside(b):
    H, L, C = b["high"], b["low"], b["close"]; s = np.zeros(len(C)); x = (H[1:-1] <= H[:-2]) & (L[1:-1] >= L[:-2]) & (H[:-2] > L[:-2]); s[2:] = np.where(x & (C[2:] > H[:-2]), 1, np.where(x & (C[2:] < L[:-2]), -1, 0)); return s
# ---------- levels, indicators ----------
def f_breakout(b, vol=False):
    C = b["close"]; hi, lo = (np.r_[np.nan, roll(C, 20, k)[:-1]] for k in ("max", "min")); v = b["volume"] >= 2 * np.r_[np.nan, roll(b["volume"], 20, "mean")[:-1]] if vol else True
    return np.where((C > hi) & v, 1, np.where((C < lo) & v, -1, 0))
def f_flag(b):
    C, S = b["close"], b["S"]; n = len(C); s = np.zeros(n); pole = np.full(n, np.nan); pole[21:] = C[10:-11] - C[:-21]; hi, lo = (np.r_[np.nan, roll(C, 10, k)[:-1]] for k in ("max", "min"))   # pole: bars t-21 to t-11; the rest: t-10 to t-1
    ok = (abs(pole) >= 5 * S) & (hi - lo <= abs(pole) / 2); return np.where(ok & (pole > 0) & (C > hi), 1, np.where(ok & (pole < 0) & (C < lo), -1, 0))
def f_round(kind):
    def f(b):
        C, S = b["close"], b["S"]; c = np.r_[np.nan, C[:-1]]; step = .5 * 10 ** np.floor(np.log10(c)); up = (np.floor(c / step + 1e-9) + 1) * step; dn = (np.ceil(c / step - 1e-9) - 1) * step
        if kind == "cross": return np.where(C > up, 1, np.where(C < dn, -1, 0))
        g = .25 * S; a = (c < up - g) & (b["high"] >= up - g) & (C < up); z = (c > dn + g) & (b["low"] <= dn + g) & (C > dn); return np.where(a & ~z, -1, np.where(z & ~a, 1, 0))
    return f
def f_golden(b): C = b["close"]; d = roll(C, 50, "mean") - roll(C, 200, "mean"); return np.nan_to_num(np.sign(d))
def f_rsi(b): r = rsi14(b["close"]); return until(r < 30, r > 50, r > 70, r < 50)
def f_macd(b):
    e = lambda x, n: pd.Series(x).ewm(span=n, adjust=False).mean().values; m = e(b["close"], 12) - e(b["close"], 26); p = np.sign(m - e(m, 9)); p[:100] = 0; return p
def f_bollinger(b): C = b["close"]; m, d = roll(C, 20, "mean"), roll(C, 20, "std"); return until(C < m - 2 * d, C > m, C > m + 2 * d, C < m)
def f_squeeze(b):
    C = b["close"]; m, d = roll(C, 20, "mean"), roll(C, 20, "std"); w = d / m; tight = pd.Series((w <= roll(w, 100, "min")) * 1.).rolling(5).max().values > 0; return np.where(tight & (C > m + 2 * d), 1, np.where(tight & (C < m - 2 * d), -1, 0))
STATE = {"golden": f_golden, "rsi": f_rsi, "macd": f_macd, "bollinger": f_bollinger}
EVENT = {"double": f_double, "shoulders": f_shoulders, "triangle": f_triangle, "flag": f_flag, "breakout": f_breakout, "breakout_vol": lambda b: f_breakout(b, True), "support": f_support, "fib382": f_fib(.382), "fib500": f_fib(.5),
         "fib618": f_fib(.618), "hammer": f_hammer, "engulfing": f_engulfing, "doji": f_doji, "soldiers": f_soldiers, "inside": f_inside, "rsi_div": f_rsi_div, "squeeze": f_squeeze, "round_stop": f_round("stop"), "round_cross": f_round("cross")}
# ---------- all coins together, calendar ----------
def new_moon_age(i):
    """days since the last new moon, on average cycles from 2000-01-06 18:14 (within about half a day of the true one)"""
    return np.asarray((i - pd.Timestamp("2000-01-06 18:14")) / pd.Timedelta("1D")) % 29.530588853
def together(name, px):
    C = px["close"]; I, one = C.index, pd.DataFrame(0., C.index, C.columns); nxt = I + pd.Timedelta("1D"); fill = lambda v: one.add(pd.Series(np.asarray(v, float), I), axis=0)      # nxt: the day the position earns
    if name == "rotation":
        F = C.ffill(limit=3); r = np.log(F).diff(); z = np.log(F / F.shift(20)) / (r.rolling(200, min_periods=100).std() * 20 ** .5); s = one.mask((z < 1).mul(z.BTC >= 2, axis=0), 1).mask((z > -1).mul(z.BTC <= -2, axis=0), -1); s["BTC"] = 0
        return s.where(s != 0).ffill(limit=19).fillna(0), s
    if name == "cme_gap":
        p = one * 0; q = p.copy(); c = C.BTC.ffill(limit=3); S = pd.Series(bars(px, "BTC")["S"], C.BTC.dropna().index).reindex(I).ffill(); L = I.tz_localize("UTC").tz_convert("America/Chicago") + pd.Timedelta("1h"); fri = None; s = 0; H, D = px["high"].BTC.values, px["low"].BTC.values
        for t in range(len(I)):                            # L: Chicago's time when the bar closes
            wd, h = L[t].weekday(), L[t].hour
            if I[t] < pd.Timestamp("2017-12-18"): continue
            if s and (D[t] <= fri <= H[t] or s * (c.iloc[t] - fri) >= 0): s = 0
            if wd == 4 and h == 16: fri = c.iloc[t]; s = 0
            if wd == 6 and h == 17 and fri and abs(c.iloc[t] - fri) >= S.iloc[t]: s = -np.sign(c.iloc[t] - fri); q.iloc[t, q.columns.get_loc("BTC")] = s
            p.iloc[t, p.columns.get_loc("BTC")] = s
        return p[["BTC"]], q[["BTC"]]
    if name == "turn_month": p = fill((nxt.day <= 3) | nxt.is_month_end)
    if name == "tuesday": p = ((C.diff() < 0) & (I.weekday.values[:, None] == 0)) * 1.
    if name == "moon": a = new_moon_age(nxt + pd.Timedelta("12h")); p = fill(np.where(a < 29.530588853 / 2, 1, -1))
    if name == "months": p = fill(np.where(nxt.month == 9, -1, np.where(nxt.month == 10, 1, 0)))
    if name == "may": p = fill(np.where((nxt.month >= 5) & (nxt.month <= 10), -1, 1))
    if name == "christmas": p = fill(((nxt.month == 12) & (nxt.day >= 25)) | ((nxt.month == 1) & (nxt.day <= 2)))
    if name == "friday13": p = -fill((nxt.day == 13) & (nxt.weekday == 4))
    if name == "halving": v = np.zeros(len(I)); [v.__setitem__(np.asarray((nxt > d) & (nxt <= d + pd.Timedelta(f"{n}D"))), w) for d in map(pd.Timestamp, HALVING["BTC"]) for n, w in ((912, -1), (547, 1))]; p = fill(v)
    if name == "news":
        p = one.copy()
        for c, D in NEWS.items():
            for d in map(pd.Timestamp, D): p.loc[(nxt > d) & (nxt <= d + pd.Timedelta("10D")), c] = -1; p.loc[(nxt >= d - pd.Timedelta("10D")) & (nxt < d), c] = 1
    if name == "alt_season":
        r = C.ffill(limit=3).pct_change(90, fill_method=None); x = r.drop(columns="BTC"); n = x.notna().sum(axis=1); f = x.gt(r.BTC, axis=0).sum(axis=1) / n; v = np.where((n >= 5) & (f >= .75), 1., np.where((n >= 5) & (f <= .25), -1., 0.))
        p = fill(v).mul(x.notna().div(n.replace(0, np.nan), axis=0).reindex(columns=C.columns).fillna(0)); p["BTC"] = -v
    p = p.where(C.notna(), 0); return p, p.diff().fillna(p).where(p != 0, 0)
def signals(name, px):
    """(positions, the moments a signal starts) of a belief, the way it is believed"""
    if name not in STATE and name not in EVENT: return together(name, px)
    P, Q = {}, {}
    for c in px["close"]:
        b = bars(px, c)
        if len(b["close"]) < 300 and px["bar"] != "1d" or len(b["close"]) < 60: continue
        with np.errstate(invalid="ignore", divide="ignore"):
            if name in STATE: p = STATE[name](b); q = np.where(np.diff(p, prepend=0) != 0, p, 0)
            else: q = np.nan_to_num(EVENT[name](b)); p = hold(q, HOLD.get(name, 20))
        P[c], Q[c] = pd.Series(p, b["i"]), pd.Series(q, b["i"])
    full = lambda d: pd.DataFrame(d).reindex(index=px["close"].index, columns=px["close"].columns)
    return full(P), full(Q).fillna(0)
VARIANTS = [(n, b) for n, s in SCALES.items() for b in s]
def moments(q): return int((q != 0).any(axis=1).sum()) if len(q) else 0
def cases(name, q, p=None):
    """separate moments: of the calendar, the stretches of its position over all coins; of a figure, the bars at which at least one coin gives it"""
    if name in STATE or name in EVENT or name in ("rotation", "cme_gap"): return moments(q)
    x = np.sign(p.drop(columns="BTC") if name == "alt_season" else p).sum(axis=1); x = np.sign(x); return int(((x != x.shift()) & (x != 0)).sum())
