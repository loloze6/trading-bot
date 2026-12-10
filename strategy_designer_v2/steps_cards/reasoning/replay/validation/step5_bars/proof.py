"""The proof of the rebuilt bars (../step5_bars.md): each held book of v8, read from its rebuilt record
(REPLAY_STEP5_BARS), run through step 5 at today's setting (make_verdict.py --measure, every window, no model call) by
the step5 part's own functions; its status and main measure against today's (its verdict folder's result.json).
    REPLAY_STEP5_BARS=/home/user/step5_bars VENV_PYTHON proof.py --out proof.json"""
import argparse, json, os, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "helper" / "parts"))
import step5 as s5  # noqa: E402


def one(key, tmp):
    b = s5.book(key)
    rebuilt = s5.rebuilt(key, b["id"]) is not None
    row = {"key": key, "rebuilt": rebuilt, "today": b["today"]["status"],
           "main_today": (b["today"].get("main_measure") or {}).get("value"), "counts_today": b["today"].get("counts")}
    if not rebuilt:
        return {**row, "reproduced": False, "why": "no rebuilt record"}
    base = Path(tmp) / str(abs(hash(key)))
    src, wins = s5.stage(b["record"], base / "full" / b["id"])
    res, last = s5.verdict(b, base / "full", base / "v")
    if res is None:
        return {**row, "windows": len(wins), "reproduced": False, "why": f"step 5 gave no verdict: {last}"}
    m1 = (res.get("main_measure") or {}).get("value")
    m0 = row["main_today"]
    rel = abs(m1 - m0) / abs(m0) if isinstance(m0, (int, float)) and isinstance(m1, (int, float)) and m0 else None
    rep = res["status"] == row["today"]
    return {**row, "windows": len(wins), "rebuilt_status": res["status"], "main_rebuilt": m1, "main_relative_difference": rel,
            "counts_rebuilt": res.get("counts"), "reproduced": rep,
            **({} if rep else {"why": f"{res['status']} on the rebuilt bars, {row['today']} in its verdict folder"})}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--out", required=True)
    x = a.parse_args()
    t0 = time.time()
    f = json.loads((s5.STEPS.parents[1] / "trading-bot/portfolios/v8_24coins/portfolio.json").read_text())
    keys = [s["research"]["key"] for s in f["strategies"]]
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(os.cpu_count() or 1) as ex:
        rows = list(ex.map(lambda k: one(k, tmp), keys))
    out = {"bars_root": os.environ.get(s5.BARS_ROOT), "held": len(rows), "rebuilt": sum(r["rebuilt"] for r in rows),
           "reproduced": sum(r["reproduced"] for r in rows), "seconds": round(time.time() - t0, 1), "books": rows}
    Path(x.out).write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("held", "rebuilt", "reproduced", "seconds")}))


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "common"))
    import pinned
    pinned.ensure()
    main()
