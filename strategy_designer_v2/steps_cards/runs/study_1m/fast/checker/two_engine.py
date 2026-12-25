"""The strategies of v8 and v28, daily ones first, rerun by the engine (joined_replay.one, unchanged) on the bot's 24 coins, windows 28 to 32 (2025-01 to 2026-08-31; all of 2022 on would take ten hours), on the joined prices the bot decides on (the author used its own series), with positions bar by bar: netting needs the hour of every trade.
  PRICE_SERIES=joined STUDY_CACHE=CACHE CACHE=DIR PF=DIR_WITH_pf_v8.json VENV_PYTHON two_engine.py   -> CACHE/two/<name>.pkl, .days.pkl. Resumable; largest weight first.
  EARLY=1 TWO=DIR_of_later_two ...   the 14 strategies the author's first files lack, windows 19 to 27 (2022-01 to 2024-12), hourly ones first (they do most of v28's trading) -> CACHE/two_early/
Why this can't leak: finished plans on past windows; nothing is chosen from them; no price after 2026-08-31 is read by a window."""
import hashlib, json, os, shutil, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import joined_replay as jo
from rebuild_traded import ROWS
EARLY = "EARLY" in os.environ; O = Path(os.environ["CACHE"]) / ("two_early" if EARLY else "two"); O.mkdir(exist_ok=True); PF = {v: json.loads((Path(os.environ["PF"]) / f"pf_{v}.json").read_text()) for v in ("v8", "v28")}; COINS = [c[:-3] for c in PF["v28"]["coins"]]; WS = list(range(19, 28) if EARLY else range(28, 33)); assert jo.W[27]["test"]["start"] <= "2025-01-02" and jo.W[31]["test"]["end"] <= "2026-08-31"
def go(j):
    n = jo.name(j[0]); f = O / f"{n}.pkl"
    if f.exists(): return n, "there"
    try:
        d, sec, bad = jo.one(j, COINS, "x"); x = pd.read_csv(jo.RAW / n / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); d.to_pickle(O / f"{n}.days.pkl"); x.to_pickle(f); shutil.rmtree(jo.RAW / n); return n, j[2]["bar"], len(d), d.coin.nunique(), round(sec), bad[:3]
    except Exception as e: return n, "FAILED", type(e).__name__, str(e)[:300]
if __name__ == "__main__":
    w = {}
    for p in PF.values():
        for s in p["strategies"]: w[s["research"]["key"]] = w.get(s["research"]["key"], 0) + s["weight"] / sum(x["weight"] for x in p["strategies"])
    J = [(k, WS, ROWS[k]) for k in sorted(w, key=lambda k: (ROWS[k]["bar"] != "1d", -w[k]))]
    if EARLY: th = set(pd.read_csv(Path(os.environ["TWO"]) / "tables/by_strategy_bot.csv.gz", usecols=["strategy"]).strategy); u28 = {s["research"]["key"] for s in PF["v28"]["strategies"]}; J = sorted([j for j in J if jo.name(j[0]) not in th], key=lambda j: (j[0] not in u28, ["1h", "4h", "1d"].index(j[2]["bar"]), -w[j[0]]))
    t = time.time(); print(len(J), "to run", flush=True)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(go, J): print(*r, round((time.time() - t) / 60, 1), "min", flush=True)
