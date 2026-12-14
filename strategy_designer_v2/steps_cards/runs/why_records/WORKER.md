# A worker session's task (runs/WHY_RECORDS_RUN.md)

You are given a shard name SHARD, a register key KEY and, for a sharded strategy, a coin list COINS. Do exactly this,
nothing else.

1. Work on branch `ccr-6624e33e-aakrpv` (commit dc6078566e4 or later). Read `runs/WHY_RECORDS_RUN.md` and
   `runs/why_records/why_records.py` (under `strategy_designer_v2/steps_cards/`).
2. Python: `/home/user/venv/bin/python` if it exists and imports pandas; otherwise create a virtual environment outside
   the repository and `pip install -r trading-bot/requirements.txt`. Call it VENV.
3. From `strategy_designer_v2/steps_cards`, run in the background (10 minutes to a few hours; wait, never kill it):
   `VENV runs/why_records/why_records.py --key "KEY" --out /tmp/why_out --python VENV [--coins COINS] > /tmp/why_out.log 2>&1`
   (`--coins` only when COINS is given). It writes `/tmp/why_out/<id>/proof.json` and prints it.
4. Create the branch `why-data/SHARD` from the current commit; copy `/tmp/why_out/<id>` to `why_records/SHARD/<id>` at
   the repository root; `git add -f why_records`; commit "data: why records shard SHARD (not for merge)" (with the
   attribution lines your environment asks for); `git push -u origin why-data/SHARD` (retry up to 4 times on network
   errors, waiting 2, 4, 8, 16 s).
5. Send the parent session ONE short message (send_message, session_id "@parent"): the shard, the branch pushed (or
   the blocker), and from proof.json: identical, chart_lines_differing, bars_files, bars_files_with_holding_target,
   and the run's minutes. If the run failed: the last 30 lines of `/tmp/why_out.log` instead.

Rules: change no other file; never push to `ccr-6624e33e-aakrpv`; open no pull request; no other work.
