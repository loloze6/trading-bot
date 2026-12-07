"""The fall alerts' proof (topic 70): deploy/trading_bot/healthcheck.sh run against a local HTTP server that records
every request's path, on a fake bot folder (summary.md and fall.json fresh), for each case below. Prints the requests.

    python3 live_preparation/leverage_cap_proof/alerts_proof.py

Expected: the liveness request (/live) in every case; then, per level, /f20 or /f30 for "success", /f20/fail or
/f30/fail at or above the level; nothing for the fall when fall.json is missing or old, or HC_FALL_ALERTS is empty."""
import http.server, json, os, subprocess, tempfile, threading, time
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "deploy/trading_bot/healthcheck.sh"
seen = []


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        seen.append(self.path)
        self.send_response(200); self.end_headers(); self.wfile.write(b"OK")

    def log_message(self, *a):
        pass


srv = http.server.HTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
ALERTS = f"0.20={base}/f20,0.30={base}/f30"


def case(fall, alerts=ALERTS, fall_age_min=0):
    with tempfile.TemporaryDirectory() as d:
        run = Path(d) / "bot/live_runs/r"
        run.mkdir(parents=True)
        (run / "summary.md").write_text("x")
        if fall is not None:
            f = run / "fall.json"
            f.write_text(json.dumps({"hour": "h", "total": 1.0, "highest": 1.0, "fall": fall, "stop_fall": 0.4}))
            t = time.time() - fall_age_min * 60
            os.utime(f, (t, t))
        seen.clear()
        env = dict(os.environ, RUN_NAME="r", HC_URL=f"{base}/live", HC_FALL_ALERTS=alerts, BOT_DIR=f"{d}/bot",
                   STATE_DIR=f"{d}/state")
        r = subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True)
        return {"exit": r.returncode, "requests": list(seen), "said": r.stdout.strip().splitlines()[1:]}


expected = {
    "fall 0.10": (case(0.10), ["/live", "/f20", "/f30"]),
    "fall 0.25": (case(0.25), ["/live", "/f20/fail", "/f30"]),
    "fall 0.35": (case(0.35), ["/live", "/f20/fail", "/f30/fail"]),
    "fall exactly 0.20": (case(0.2), ["/live", "/f20/fail", "/f30"]),
    "no fall.json": (case(None), ["/live"]),
    "fall.json 100 min old": (case(0.35, fall_age_min=100), ["/live"]),
    "HC_FALL_ALERTS empty": (case(0.35, alerts=""), ["/live"]),
}
out = {k: {**got, "expected": exp, "pass": got["requests"] == exp and got["exit"] == 0} for k, (got, exp) in expected.items()}
print(json.dumps(out, indent=1))
(Path(__file__).resolve().parent / "alerts_result.json").write_text(json.dumps(out, indent=1) + "\n")
print("ALL PASS" if all(v["pass"] for v in out.values()) else "FAIL")
