"""The one reading of 2022-01-01 to 2026-08-31 for direction 5's candidate. NOT RUN before the study session answers yes.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/final.py rehearse      the same code on the days to 2021 (must give strategy C's published figures); loads nothing later
  ... final.py fetch      allowed on its own (final_reads/limits_fetch_ok.txt), counts candles, shows no price: Binance spot minutes 2021-09 to 2026-08, Kraken Futures' minutes (trades and mark price) 2022-03-24 to 2026-08
  ... final.py read       once, after the yes (final_reads/limits_yes.txt): writes ../final_reads/limits_k4_half.json first and refuses a second time
THE CANDIDATE, nothing left to choose (c_falls.py, `k4 half`): on each of the 25 research coins, 90 days after its first candle, at every hour's close, a purchase waits 60 minutes at 4 usual hourly moves (30 days) under the close, a quarter of the
coin's money; out at a limit at half the way back to that close, else at market 4 hours after the decision. Limit 2 bps, market 9.5 bps, funding.
IT HOLDS (written 2026-12-24, before anything after 2021 was loaded; made harder the same night to follow rule 16) if all of, orders filled only 20 bps beyond, after costs:
 (1) Binance's minutes: Sharpe at least 0.5; (2) one hour late: above 0; (3) Kraken Futures' MARK price from 2022-03-24, for the levels, the fills and the market orders: Sharpe at least 0.5; (4) one hour late: above 0;
 (5) Kraken with a limit filled only when Kraken's own trades go a tick beyond: Sharpe above 0; (6) the same one hour late: above 0 (5 and 6: the study session's terms, 2026-12-24).
Shown, no bar: a tick beyond, by year, without the market's move, without the 10 best days, beside the bot, share filled.
Kraken by its trades: levels, market orders and values at its mark price (its last trade can be hours old); a limit is filled by its trades only: an empty minute fills nothing.
Why this can't leak: the rule was chosen on days to 2021 and is imported unchanged; the days before 2022 only warm the usual move up."""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, c_falls
RULE, F0, KEEP = c_falls.V["k4 half"], "2022-01-01", sim.HERE.parent / "final_reads/limits_k4_half.json"
def merge(m, t):
    """Kraken: a = the mark price's minutes, with the trades' highs and lows where something traded."""
    q = np.arange(len(m["c"])) + m["t0"] - t["t0"]; ok = (q >= 0) & (q < len(t["c"])); k = np.clip(q, 0, len(t["c"]) - 1); on = ok & (t["v"][k] > 0)
    return m | {"h": np.where(on, t["h"][k], -np.inf), "l": np.where(on, t["l"][k], np.inf), "v": np.where(on, t["v"][k], 0.0), "tick": np.zeros(len(q))}
def kraken(c, _): return merge(*(sim.load(c, f"final/{n}") for n in ("mark", "trade")))
def mark(c, _): return sim.load(c, "final/mark")
def judge(book, name, **k): return book.result(c_falls.rule, name, RULE, save=False, verbose=False, **k)
if __name__ == "__main__":
    what = sys.argv[1]
    if what == "rehearse":
        import book
        assert book.FOLDER == "choose"; o = judge(book, "rehearsal")[0]; book.table([o]); p = next(q for q in map(json.loads, (sim.HERE / "results.jsonl").open()) if q["name"] == "C k4 half"); same = [k for k in ("sharpe", "t", "gain a filled trade, bps", "late") if o[k] == p[k]] + [k for k in ("t", "sharpe") if o["20 bps beyond"][k] == p["20 bps beyond"][k]]; print("equal to the published figures:", len(same), "of 6")
    if what == "fetch":
        import fast, fetch_minutes as fm
        assert (KEEP.parent / "limits_fetch_ok.txt").exists(), "the study session's yes to the fetch is not on file"
        with ProcessPoolExecutor(4) as ex:
            for r in ex.map(fm.coin, [("final", "spot", c, pd.period_range("2021-09", "2026-08", freq="M"), "2026-09-01") for c in fast.COINS]): print(*r, flush=True)
            for kind in ("trade", "mark"):
                for r in ex.map(fm.kraken, fast.COINS, [kind] * len(fast.COINS), [f"final/{kind}"] * len(fast.COINS), ["2026-09-01"] * len(fast.COINS)): print(kind, *r, flush=True)
    if what == "read":
        assert (KEEP.parent / "limits_yes.txt").exists(), "the study session's yes is not on file"; assert not KEEP.exists(), "2022 on was already read"
        KEEP.write_text(json.dumps({"name": "limits k4 half", "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n"); import book, fast
        out = {}
        for n, folder, load, first in (("Binance", "final", sim.load, F0), ("Kraken mark", "final", mark, "2022-03-24"), ("Kraken trades", "final", kraken, "2022-03-24")):
            book.FOLDER, book.LOAD, book.FROM = folder, load, first; book.COINS = [c for c in fast.COINS if (sim.CACHE / ("final" if n == "Binance" else "final/mark") / f"{c}.npz").exists()]; o, T, d = judge(book, n); book.table([o]); out[n] = o; d.rename("x").to_csv(sim.HERE / f"daily/final k4 half {n}.csv.gz", float_format="%.6g")
        b, k = out["Binance"], out["Kraken mark"]; out["holds"] = {"1": b["20 bps beyond"]["sharpe"] >= .5, "2": b["20 bps beyond, late"]["sharpe"] > 0, "3": k["20 bps beyond"]["sharpe"] >= .5, "4": k["20 bps beyond, late"]["sharpe"] > 0, "5": (q := out["Kraken trades"])["sharpe"] > 0, "6": q["late"]["sharpe"] > 0}; print(out["holds"]); KEEP.write_text(json.dumps(json.loads(KEEP.read_text()) | out, indent=1) + "\n")
