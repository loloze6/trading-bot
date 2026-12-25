"""Work 19, part C, group 3: the two records that pass step 5 at t 2.11 (n 39 and n 44) made once more, their per-window folders KEPT, for the true-close reading of step 5 (topic 87; asked by the study session, 25 December).   VENV_PYTHON -W ignore whole/keep_c3.py
Same light copy, same code and prices as part_c3.py; nothing is written over: C3.csv and days/C3 are only read. MUST BE THE SAME as C3.csv: t and answers of steps 5 and 6, Sharpe, and the days, byte for byte; else said."""
import csv, gzip, json, subprocess, time
from concurrent.futures import ProcessPoolExecutor
import part_c3; import part_d3 as p
TWO = [j for j in p.JOBS if j["n"] in (39, 44)]
def again(j):
    c = p.cr(); b = next(x for x in json.loads(c.REGISTER.read_text()) if x["key"] == j["key"]); run, i = b["run"], b["id"]; k = p.Path(f"/tmp/whole_keep_{j['n']}.json"); k.write_text(json.dumps([j["key"]])); t0 = time.time()
    r = subprocess.run([p.PY, str(p.S / "orchestration/common_record/helper/common_record.py"), "--register", "--keys-file", str(k), "--python", p.PY], cwd=p.COPY, capture_output=True, text=True); k.unlink(); p.Path(f"/root/whole_logs/keep_{j['n']}.log").write_text(r.stdout + r.stderr)
    new = json.loads((p.S / "orchestration/common_record" / run / f"{i}.json").read_text()); rec = p.S / "04_backtest" / run / "common/backtests" / i; was = next(q for q in csv.DictReader(p.OUT.open()) if q["n"] == str(j["n"]))
    import backtest as bt; d = bt.book_days(rec, c.coins.common_record_coins()); text = d[["day", "coin", "ret", "prev_pos", "turn"]].to_csv(index=False, float_format="%.6g").encode(); sh = next(x["value"] for x in new["step6"]["measures"] if x["measure"] == "sharpe_min")
    return {"n": j["n"], "t": (was["t now"], new["step5"]["statistic"]), "same t": float(was["t now"]) == new["step5"]["statistic"], "same answers": (was["step5 now"], was["step6 now"]) == (new["step5"]["status"], new["step6"]["status"]), "same sharpe": float(was["sharpe now"]) == sh, "same days": gzip.open(p.DAYS / f"{j['n']}.csv.gz").read() == text, "windows kept": len(list(rec.glob("*/w*/bars.csv.gz"))), "asked": was["asked"], "MB kept": round(sum(f.stat().st_size for f in rec.rglob("*") if f.is_file()) / 1e6, 1), "seconds": round(time.time() - t0), "folder": str(rec)}
if __name__ == "__main__":
    p.left = lambda: TWO; p.setup()
    with ProcessPoolExecutor(2) as ex: [print(json.dumps(x, indent=1), flush=True) for x in ex.map(again, TWO)]
