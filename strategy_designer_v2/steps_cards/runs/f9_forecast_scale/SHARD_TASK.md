# F9 part 2: one shard of the reruns (for a session helping the F9 session)

Task: rerun some v8 strategies' common records with the measured forecast scalar (`scalar.py`, `scalar.json`), each
with its steps 5 and 6, and push their summary files. Nothing else: no change to any other file, no merge.

## Setup (once)
```
cd <repository root>          # on your branch, made from f9-forecast-scale
python3 -m venv /tmp/f9venv && /tmp/f9venv/bin/pip install -q -r trading-bot/requirements.txt
cd strategy_designer_v2/steps_cards/runs/f9_forecast_scale
```

## Each strategy (one command each, in the background, timeout 2 hours)
```
/tmp/f9venv/bin/python rerun_v8.py /tmp/f9 --mode scalar BOOK_PREFIX
```
About 30 minutes for a daily strategy. Run them one after the other (each uses every core).

For 092-01 (4h bars, about 3 hours in all): three shards, one after the other, each its own background command,
then the assembly (steps 5 and 6):
```
/tmp/f9venv/bin/python rerun_v8.py /tmp/f9 --mode scalar 092-01 --coins COINS_1
/tmp/f9venv/bin/python rerun_v8.py /tmp/f9 --mode scalar 092-01 --coins COINS_2
/tmp/f9venv/bin/python rerun_v8.py /tmp/f9 --mode scalar 092-01 --coins COINS_3
/tmp/f9venv/bin/python rerun_v8.py /tmp/f9 --mode scalar 092-01 --assemble
```

## When each is done
The last line of a record's output names its step 5 and step 6. Its summary files are in
`runs/f9_forecast_scale/records/scalar/<id>/`. Commit only that folder (`git add` that path) and push your branch.
When all yours are pushed, send the F9 session ("@parent") one message: your branch, each strategy's step 5 and step 6
line, the minutes each took, and anything that failed (with its error). If a command fails, do not change any code:
report it.
