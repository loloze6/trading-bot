"""A repair of a figure already read (asked by the study session, 2026-12-24, after direction 11's finding): Kraken Futures' TRADE candles open at the close of the candle before, so the low of an order's first minute can be a trade made BEFORE the order.
The verdict (FAILS, conditions 1 to 4) does not hang on these candles and does not reopen; nothing is chosen.
  STUDY_CACHE=DIR VENV_PYTHON limits/first_minute.py
The one reading's `Kraken trades` orders, unchanged, four ways: as read (must give its figures) | `first minute`: in an order's first minute the low counts only if it is under the open | `any minute`: the same in every minute | `dropped`: no fill in the first minute.
`any minute` is the right one: the first candle WITH A TRADE after the order may come minutes later, and it too opens at a trade older than the order. (My first version said later minutes were safe: wrong.) A true low under the limit is not lost: it is under its open, or was already
counted a candle before; only a new trade at exactly the old price is missed.
Why this can't leak: the same orders and days as the reading, with fewer fills."""
import json
import numpy as np, sim, book, c_falls, final, fast
def load(c, how):
    a = final.kraken(c, 0); i = np.arange(len(a["l"])) % 60 == 0
    if how != "as read":
        if how == "any minute": i[:] = True
        t = sim.load(c, "final/trade"); q = np.arange(len(a["l"])) + a["t0"] - t["t0"]; ok = (q >= 0) & (q < len(t["o"])); o = np.where(ok, t["o"][np.clip(q, 0, len(t["o"]) - 1)], np.nan); a["l"] = np.where(i & ((how == "dropped") | ~(a["l"] < o * (1 - 1e-12))), np.inf, a["l"])
    return a
if __name__ == "__main__":
    book.FROM = "2022-03-24"; book.COINS = [c for c in fast.COINS if (sim.CACHE / f"final/mark/{c}.npz").exists()]; out = {}
    for how in ("as read", "first minute", "any minute", "dropped"):
        book.FOLDER = how; book.LOAD = load; o, T, d = book.result(c_falls.rule, how, c_falls.V["k4 half"], save=False, verbose=False); k = T[(T.em >= 0) & (T.day >= book.FROM)]
        out[how] = {"fills": len(k), "of them in the first minute": int((k.em == k.i + 1).sum()), "gain a fill after costs, bps": o["after costs"], "right": o["right, of 100"], "sharpe": o["sharpe"], "t": o["t"], "late": o["late"]["sharpe"], "20 bps": o["20 bps beyond"]["sharpe"], "20 bps, late": o["20 bps beyond, late"]["sharpe"], "by year": o["sharpe by year"]}; print(how, out[how], flush=True)
        if how == "as read": R = json.loads(final.KEEP.read_text())["Kraken trades"]; assert (o["sharpe"], o["after costs"], o["late"]) == (R["sharpe"], R["after costs"], R["late"]), "the reading is not reproduced"
    (sim.HERE / "first_minute.json").write_text(json.dumps(out, indent=1) + "\n")
