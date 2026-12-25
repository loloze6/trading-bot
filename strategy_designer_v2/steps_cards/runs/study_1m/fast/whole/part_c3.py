"""Work 19 `whole`, PART C, GROUP 3: 18 common records made again IN FULL, for the scales session.   VENV_PYTHON -W ignore whole/part_c3.py setup | run [side] | read      -> whole/C3.csv, whole/days/C3/<n>.csv.gz
The very code of part_d3.py (its header says how, what counts as complete, the proof, what is read, why it can't leak), in the same light copy; only the list, the file names and the numbers change: n = the place in part C, from 0 (37 to 54).
EXPECTED, written before any new answer of these 18 is opened. Seen before: jobs.csv's old answers; my group 3 of part D, among them its n 38, whose old t (1.8954) and missing windows (86) are those of n 38 here: probably the same book under another key, so its answer is known, not guessed.
 Step 5 (7 confirmed, 10 inconclusive, 1 no effect): 0 confirmed fall; 1 inconclusive becomes confirmed (n 40, or n 53 at t 1.95).
 Step 6 (6 profitable, 12 not): 2 of the 6 fall (n 38, known; one of the dailies that lacked 89 windows, n 42 first); 0 of the 12 rise. The hourly one (n 37) stays not profitable.
 In all 3 answers of 36. Proof one: the same days everywhere."""
import csv, subprocess, sys
import part_d3 as p
p.JOBS = [dict(r, n=i) for i, r in enumerate(q for q in csv.DictReader(open(p.HERE / "jobs.csv")) if q["part"] == "C") if r["group"] == "3"]; p.OUT = p.HERE / "C3.csv"; p.DAYS = p.HERE / "days/C3"
def commit(n):
    g = lambda *a: subprocess.run(["git", "-C", str(p.HERE), *a], capture_output=True, text=True); g("add", "C3.csv", "days/C3"); g("commit", "-qm", f"whole C3: record {n} (part C, group 3, 18 records) made again in full\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_012maTgXfygdtF4AZuM1BzeQ"); q = g("push", "-q", "origin", "study-1m-twins-20261224"); q.returncode and print("push:", q.stderr[-300:], flush=True)
p.commit = commit
if __name__ == "__main__": {"setup": p.setup, "run": p.run, "read": p.read}[sys.argv[1]](*sys.argv[2:])
