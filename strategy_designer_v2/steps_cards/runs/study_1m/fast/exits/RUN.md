# Direction 10, exits: win big and lose small (started 2026-12-24, 00:05 Paris)
Question: the same entry can win or lose by its exit: which exits pay, measured for themselves? Everything stops at 2021-12-31.

Purpose and outcomes expected: written in the header of each script before its result (`bot_exits.py`: 11 rules on the bot's own trades; `turtle.py`: 8 variants). Bar: t 2.9, for up to 30 variants.

| Script | What | State |
|---|---|---|
| `minutes.py` | Binance spot's one-minute candles, 20 coins, outside git | done |
| `sim.py` | follows an exit minute by minute; its test: random entries on prices without memory must earn nothing | done, passes |
| `bot_exits.py` | the bot's own trades: their profile, then 11 exit rules | rules written, not run |
| `turtle.py` | the Turtle rule at 4 scales | rules written, not run |
