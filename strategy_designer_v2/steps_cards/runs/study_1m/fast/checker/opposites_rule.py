"""Dig 19, the one rule rebuilt (author: opposites/RUN.md part 4, commit cf5b7f76a8a, read as a MISS on A and B). Own lists (opposites_lists.py, made before the rule), own prices, own reading of funding; nothing of the author imported, their daily file read only to compare at the end.
  CACHE=DIR COSTS=by_coin.csv BOT=bot_days.csv.gz [THEIRS=rule_days.csv.gz] VENV_PYTHON -W ignore opposites_rule.py fetch | marks | run    -> opposites_rule.json
WRITTEN BEFORE ANY NUMBER OF MINE (25 December, 17:30 Paris).
BOOK. Bitcoin 1 held, the list's other coins sold for 1 in equal parts, set again at each close. A = places 1 to 60, B = 101 to 160; spot lists to 2021-12 (bitcoin pays 0.0237 % a day, the author's stated choice), perpetuals and their funding from 2022. Costs on every dollar moved: the measured one by coin and year, else 9.5 / 15 / 25 bps by place (to 50, 100, beyond). Sized to 10 % a year by the 90 days before (60 at least); a quarter to it, three quarters to the bot.
RULE. L = sum over 90 days of (average listed coin less bitcoin); tomorrow out, both sides, if L > 0. No day counted before L exists.
ASKED OF THE RESULT. HOLDS if both lists miss the +0.2 on my prices and the eight main figures come back within 0.05 (A) and 0.08 (B). A MISS CAN BE FALSE TOO, so also: (1) token exchanges, all of them; (2) costs at nothing and doubled: is it the cost that makes it miss; (3) my own bot days (engine's costs) in place of theirs; (4) is "standing aside does harm since 2022, -0.17 (0.05)" the choice of days, or just being out of something that paid: calendars moved at random; and its error when months, 90-day blocks or halves of the coins are redrawn; (5) one day late; (6) the most one coin takes, on the mark, share of the day; largest share of any day beside it.
Why this can't leak: lists read the 90 days before a month; sizes and L are shifted by one day; marks only say what was lost; no day after 2026-08-31 is asked for or kept."""
import io, json, os, sys, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A
from moving_lists import V, base
C = Path(os.environ["CACHE"]); H = Path(__file__).resolve().parent; END = pd.Timestamp("2026-08-31"); D1 = pd.Timedelta("1D"); FU = C / "opp_fund"; FU.mkdir(exist_ok=True); MK = C / "opp_mark"; MK.mkdir(exist_ok=True)
LP = pd.read_csv(H / "opposites_lists.csv.gz", parse_dates=["month"]); LS = pd.read_csv(H / "opposites_lists_spot.csv.gz", parse_dates=["month"]); LP = LP[LP.month >= "2022"]
SWAP = {"spot": {"COCOS": ("2021-01-23", 1000), "DREP": ("2021-04-02", 100), "BTCST": ("2021-03-19", .1), "SUN": ("2021-06-18", .001)}, "perp": {"BNX": ("2023-02-22", .01)}}
def arch(k):
    for i in range(5):
        try: z = zipfile.ZipFile(io.BytesIO(A.get(V + k))); return z.open(z.namelist()[0]).read()
        except RuntimeError as e:
            if "404" in str(e): return None
        except Exception: pass
    raise RuntimeError("failed " + k)
def fetch():
    J = sorted({(c, str(m)[:7]) for c, m, p in zip(LP.coin, LP.month, LP.place) if p <= 160} | {("BTC", str(m)[:7]) for m in LP.month.unique()}); J = [j for j in J if not (FU / f"{j[0]}_{j[1]}.pkl").exists()]
    def one(j):
        b = arch(f"data/futures/um/monthly/fundingRate/{j[0]}USDT/{j[0]}USDT-fundingRate-{j[1]}.zip"); x = None
        if b is not None: x = pd.read_csv(io.BytesIO(b)); x = pd.Series(x.iloc[:, -1].astype(float).to_numpy(), pd.to_datetime(x.iloc[:, 0], unit="ms")).resample("D").sum()
        pd.to_pickle(x, FU / f"{j[0]}_{j[1]}.pkl"); return x is not None
    with ThreadPoolExecutor(32) as ex: r = list(ex.map(one, J))
    print("funding, coin-months asked", len(r), "found", sum(r), flush=True)
def prices(swap=True):
    out = {}
    for n, f in (("perp", "opp_raw.pkl"), ("spot", "opp_spot.pkl")):
        X = pd.read_pickle(C / f); ok = X["dollars"] > 0; c = X["close"].where(ok); hi = X["high"].where(ok)
        if swap:
            for k, (d, m) in SWAP[n].items(): b = c.index < d; c.loc[b, k] *= m; hi.loc[b, k] *= m
        out[n] = c.ffill(), hi
    return out
if __name__ == "__main__" and sys.argv[1] == "fetch": fetch()
