"""Work 19, part A, group 3 (18 records, taken over by direction 3's session): remake.py's make(), unchanged, on these 18 lines of jobs.csv.   nohup VENV_PYTHON -W ignore whole/remake_a3.py COPY [NUMBER at most]     resumable
Written to whole/A3.csv and whole/days/A3/, apart from the other groups of part A, so that two branches never write one file; committed and pushed on this session's branch after each record.
Coins read: common_record_coins(), named (remake.py stops if a final coin is among them). Why this can't leak: remake.py's note."""
import sys; from pathlib import Path
import pandas as pd
import remake as R
P, BRANCH, SESSION = "A3", "study-1m-crowd-20261223", "session_012maTgVtL2qcqzxLgd3Vy3k"
copy = Path(sys.argv[1]).resolve(); most = int(sys.argv[2]) if len(sys.argv) > 2 else 999; J = pd.read_csv(R.H / "jobs.csv"); J = J[(J.part == "A") & (J.group == 3)]; assert len(J) == 18; p = R.H / f"{P}.csv"; done = set(pd.read_csv(p).key) if p.exists() else set()
assert R.git("branch", "--show-current").stdout.strip() == BRANCH
for k in [k for k in J.key if k not in done][:most]:
    try: r = R.make(k, P, copy)
    except Exception as e: print("FAILED", k, type(e).__name__, str(e)[:300], flush=True); continue
    print(r["name"], r["bar"], k[-50:], "| complete", r["complete"], r["present"], "/", r["asked"], "| old days", r["old coin-days"], "gone", r["old coin-days gone"], "differ", r["old coin-days that differ"], "|", r["step5 then"], "->", r["step5 now"], r["t then"], r["t now"], "|", r["step6 then"], "->", r["step6 now"], r["sharpe then"], r["sharpe now"], "|", r["seconds"], "s", flush=True)
    st = R.git("status", "--porcelain", "--", *(f"strategy_designer_v2/steps_cards/{x}" for x in ("04_backtest", "05_verification", "06_profitability", "orchestration/common_record"))).stdout; assert not st, st[:300]
    rel = str(R.H.relative_to(R.REPO)); R.git("add", rel); c = R.git("commit", "-q", "-m", f"Work 19, part A group 3: {k[:60]} made again in full\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/{SESSION}", "--", rel); q = R.git("push", "-q", "origin", f"HEAD:{BRANCH}")
    for x, n in ((c, "commit"), (q, "push")): x.returncode and print(n + ":", x.stderr[-300:], flush=True)
print("end", flush=True)
