# Stage 4: hosting, then a connectivity run

(`00_plan.md`, stage 4. Words: `03_operations.md` (a run, a start, a clean stop, a hard stop), `02_paper_mode.md`,
`02_records.md`.)
Status: **done** (2026-12-08): specified (D1 to D11, 2026-12-04), built, installed on netcup (2026-12-06), the connectivity run passed (2026-12-08; the report below).

## Business objective, one question
**Where does the bot run so that it is always on, restarts by itself after a crash or a reboot, tells the operator
when it is down, and keeps the keys safe; and does a 2 to 3 day `paper` run there prove it connects, reads prices on
time, records its orders and survives a restart?**

## The words
| Word | Meaning |
|---|---|
| **The host** | the machine the bot runs on, always on, rented; the operator administers it |
| **The service** | the bot's process as the host's service manager (systemd) runs it: started at boot, restarted after a crash |
| **The connectivity run** | a `paper` run of 2 to 3 days on the host; judged on connection, timing, records and restarts, never on profit |

## Today (measured 2026-12-04, before any host)
A `paper` run of v8 on 21 coins (the 14 coins where all 15 strategies were tested and the 7 final coins: 315
instances), on a simulated clock with the local hourly files (the measurement script: `04_hosting/measure_paper.py`):

| What | Measured |
|---|---|
| Memory, at its peak | 1.1 GB |
| Warm-up at each start (one core at 100 %) | about 17 min (1,001 s) |
| Each hourly cycle after the warm-up | about 2 s (median of 3) |
| Disk per start | 31 MB (the warm-up's candles); the records add well under 1 MB a day |
| Processor | one core: `paper` feeds its instances in one process |
| The code and its environment | the code 21 MB (`trading-bot/` without `local_data/`); the venv 0.55 GB |

**Warm-up (checked 2026-12-04, at the designer's request):** `run_portfolio --mode paper|live` runs
`live/portfolio_paper.py`, not the legacy `core/launcher.py`. Each instance is fed exactly 2 × `required_bars` of its
own bars before its first decision, from Kraken's completed hourly candles, as the backtest; `required_bars` is the
largest of the regime detector's and the strategies' needs (`strategies/main_strategy.py`), so a regime needing 475
daily bars gets 950 days. An instance not covered or not ready: the run refuses to start, naming each
(`02_warm_up.md`). Measured above: 315 of 315 instances warmed, none refused.

**Finding:** a start is blind for the warm-up (about 17 min here). A start at 14:50 decides its 15:00 cycle at about
15:07: the replay proof's 60 s timing check fails that cycle. Measured on the host in the connectivity run; no code
change proposed now.

## The decisions
| # | Decision | Status |
|---|---|---|
| D1 | Where | **decided**: netcup, Europe (Germany or Austria) |
| D2 | The host's size | **decided**: netcup VPS 500 G12.5, 4 GB, 9.58 EUR a month |
| D3 | The system and the install | **decided**: Debian 13, one install command, a read-only GitHub key, the phone as backup |
| D4 | Restart after a crash or a reboot | **decided**: systemd; restarted after a crash, at most 3 times an hour |
| D5 | The key | **decided**: read-only, in a protected file on the host; replaced by the trading key on 2026-12-09 (L2, `06_live.md`) |
| D6 | Access to the host | **decided**: SSH keys only, firewall in |
| D7 | Alerts | **decided**: a dead man's switch at healthchecks.io, by email |
| D8 | Seeing the state | **decided**: one command, `status` |
| D9 | Updates | **decided**: security fixes automatic, reboots by hand, packages and code never automatic |
| D10 | The connectivity run's portfolio | **decided**: v8 on 20 coins (FET out, 2026-12-06), size 1, no stop; about 100 USD on the account |
| D11 | The connectivity run's checks and pass condition | **decided**: 8 checks; the tests, then 24 h without a fault |

### D1. Where: netcup, Europe (decided, ordered 2026-12-04)
A rented virtual server (VPS) at netcup GmbH (Karlsruhe, since 2008), location "No preference Europe" (netcup's data
centres in Germany or Austria, both in the EU), monthly, no commitment beyond a month.

Chosen after four hosts were checked on their own order pages by the operator (2026-12-04), and their customer reviews
and independent tests read:

| Host | 4 GB, VAT included | Why not |
|---|---|---|
| OVHcloud, France | about 4.60 to 8.65 EUR | the small plan sold out; no European location available |
| Hetzner, Germany | 21.59 EUR (CPX22; the cheap Cost-Optimized plans "temporarily unavailable": Hetzner limits new servers for new customers, a hardware shortage) | 2.3 times netcup for the same size |
| IONOS, France | 14.40 EUR + 10 EUR set-up | 1.5 times netcup |
| Contabo, Germany | 6.60 EUR + 2.40 EUR set-up (4 vCPU, 8 GB) | the cheapest, but independent tests rate its processor and memory weak (2.3/10, Experte 2026) and one measured 99.91 % uptime; the bot's outages are restarts from flat |
| Small hosts found on a comparison site (3.50 to 12 EUR) | | little known; the host will hold a trading key at stage 6 (two of them, AlexHost and Aeza, to avoid) |

**netcup's terms (read 2026-12-04, `https://www.netcup.com/en/terms-and-conditions`):** a contract with no end date,
cancelled with one month's notice to the end of a month (so up to about two months paid after a decision to stop);
no automatic renewal for a consumer; price changes with six weeks' notice and the right to cancel; crypto **mining**
forbidden, trading bots not mentioned; an availability of 99.6 % a year promised (about 35 h); **no backups by
netcup** (the host holds nothing that is not in git or rebuilt by the install); paid monthly in advance.

**Distance to Kraken does not matter:** the bot decides 3 s after each hour; Kraken publishes the hour's candle within
2 s. **The country:** Kraken ties the account to where the operator lives (France); the host is in the EU. The first
command on the host is the read-only check (`python main.py live_check`), without then with the key.

### D2. The host's size: netcup VPS 500 G12.5 (decided, ordered 2026-12-04)
2 vCore, 4 GB of memory, 64 GB disk; **9.58 EUR a month** VAT included (the server 8.98 + its IPv4 address 0.60),
no set-up fee; the first month 3.58 EUR (a one-off discount).

| Need (measured above) | Given | Margin |
|---|---|---|
| Memory: 1.1 GB for the bot, about 0.3 GB for Debian | 4 GB | about 2.5 GB, and room for more coins |
| Processor: one core at 100 % for the 17 min warm-up, then about 2 s an hour | 2 cores | the second keeps the host usable during a warm-up |
| Disk: Debian about 3 GB, the venv 0.55 GB, the code 21 MB, 31 MB per start, under 1 MB a day | 64 GB | about 60 GB |

| Option | Why not |
|---|---|
| 2 GB of memory | 1.1 GB plus Debian leaves too little; out of memory, the system kills the bot (a hard stop; in `live` the positions stay open) |
| More cores or memory | the warm-up uses one core; nothing else uses more |

Measured again on the host in the connectivity run: the warm-up time, the memory at its peak, the disk per day.

### D3. The system and the install (decided)
| What | Choice | Why |
|---|---|---|
| System | Debian 13, chosen in netcup's server panel (SCP, "reinstall") | its Python is 3.13, the venv's (`requirements.txt` installs on 3.13, checked here) |
| Clock | UTC, synced by `systemd-timesyncd`; `timedatectl` shows "synchronized: yes" | the bot decides 3 s after each hour |
| Who runs the bot | a user `bot`, no administrator rights | a fault in the bot cannot change the system |
| The code | `/opt/trading-bot`: `master`, by one rule: what the bot needs to run, nothing of the research: `trading-bot/` without `local_data/`, `strategy-research/tools/recorder/` (imported by the bot) and `deploy/`: 22 MB of files, 0.41 GB of git's records (a shallow clone, file contents fetched only for these folders; the full history is 3.3 GB) | |
| Access to GitHub | a read-only deploy key made on the host, added by the operator in the repository's settings | the repository is private; the host can read, never write |
| The packages | a venv at `/opt/trading-bot/venv` from the pinned `requirements.txt` | the backtests' versions |
| The run folder | where the bot writes it: `trading-bot/live_runs/<NAME>/` | git ignores the session files: an update never touches them |
| The install | one script in git, `deploy/trading_bot/install.sh`, run once as administrator by one pasted command; safe to run twice | the recorder's pattern (`deploy/kraken_recorder/`) |
| Updating the code (`03_operations.md`, case 8) | one command: `git pull`, then a restart of the same run (RUNBOOK today: stop, `git pull`, `install.sh`, start; a planned change: `stop_keep` first, `06_live.md`) | |
| Acting when away | the phone: an SSH app (Termius) set up in the guided session; netcup's panel in the browser (web console, restart and stop buttons); at stage 6, Kraken's app (close the positions, delete the key) | the operator's PC is not on all the time |

The install files reach the host through `master`: merged on the operator's go before the install.

| Option | Why not |
|---|---|
| Ubuntu | another Python version to install |
| Docker | another layer to learn and keep up to date, for one process |
| Copying files by hand | no record of the code version; an update means doing it again |
| Running as root | one fault with full power over the host |
| This cloud session doing the install | it cannot reach the host (its outbound SSH is refused), and the host will hold the keys: only the operator holds its access |

### D4. Restart after a crash or a reboot (decided)
The bot is a systemd service (`deploy/trading_bot/`, installed by `install.sh`), started at boot. It uses the bot's
exit codes as they are (`main.py`: 0 after a clean stop or the safety stop, 1 after a refusal or an error); no code
change.

| Event (`03_operations.md`) | The host | Then |
|---|---|---|
| The operator stops the service (case 1) | `SIGTERM`: a clean stop, exit 0 | stays stopped |
| A planned reboot (case 2) | `SIGTERM` before switching off; started again at boot | a new start from flat |
| A power cut, the host crashing (case 3) | a hard stop | started at boot, from flat; what was open is closed at the first cycle |
| The bot crashing (case 3: an error, out of memory) | restarted after 60 s | 3 failures within an hour: no more restarts, the service "failed", an alert (D7) |
| The safety stop (case 5) | exit 0 | stays stopped; the run refuses to start again |
| A refusal (no key, the run marked stopped, the lock: case 14) | exit 1, tried again | within the same limit of 3 an hour, then "failed" and an alert |

**The run it runs:** `/etc/trading-bot/run.env` (not in git): the run's name, the portfolio file, the mode. A new run
(cases 6 and 7): edit the file, restart. The bot is given 300 s to stop cleanly before it is killed (120 s until 2026-12-08, `06_live.md`).

| Option | Why not |
|---|---|
| The recorder's `supervise.sh` | a second layer doing systemd's job |
| Restart at boot only | a crash between reboots leaves the bot down until seen |
| Restart without limit | a bot failing at each start would loop unseen |

### D5. The Kraken key (decided)
| Point | Choice |
|---|---|
| The key for `paper` | a Kraken Futures API key, **read only**, withdrawal: no access; made by the operator on Kraken Futures' website |
| Restricted to the host | if Kraken's form offers to limit the key to an IP address: the host's address (not known whether Kraken Futures offers it) |
| Where | `/etc/trading-bot/kraken.env` (owner root, group `bot`, mode 0640), two lines `KRAKEN_FUTURES_API_KEY=` and `KRAKEN_FUTURES_API_SECRET=`, the variables `live/kraken.py` reads; loaded by the service (`EnvironmentFile=`) |
| How it gets there | pasted by the operator in a text editor on the host during the guided session; never on a command line (the shell keeps its history) |
| Never | in git, in a chat, in an email, in a log (the bot never writes it) |
| If it leaks | deleted on Kraken's website (it stops at once), a new one pasted, the bot restarted |
| Stage 6 | a trading key, never withdrawal, replaces it; the read-only key deleted |

| Option | Why not |
|---|---|
| In `run.env` or the service file | easier to print by mistake (`systemctl show` prints a service's settings) |
| A full-access key now | `paper` only reads |
| A password manager on the host | heavy for two lines; the protected file is enough |

### D6. Access to the host (decided)
| Point | Choice |
|---|---|
| Logging in | SSH keys only: one made on the operator's PC, one in the phone's SSH app (Termius); the private halves never leave those devices |
| Passwords | password login and direct root login switched off (`sshd`), **only after** the key is checked to work in a second window |
| The root password from netcup's email | changed in the guided session, kept in the operator's password manager; used only by netcup's web console (the backup) |
| Firewall | `ufw`, set by `install.sh`: everything in refused except SSH; everything out allowed |

| Option | Why not |
|---|---|
| Out allowed to Kraken only | Kraken is behind Cloudflare, whose addresses change; the host also needs GitHub and Debian's updates |
| fail2ban | with passwords off there is nothing to guess |
| Password login kept | the commonest way small servers are broken into |

### D7. Alerts (decided)
**A dead man's switch** (an alarm that rings when an expected signal stops) at healthchecks.io (free plan; a small
company in Latvia, since 2015, open source).

| Part | What |
|---|---|
| On the host | a systemd timer, every 15 min: if the run's `summary.md` was rewritten less than 90 min ago (the bot rewrites it at every cycle), one HTTPS request to the check's address |
| At healthchecks.io | period 15 min, grace 45 min: no signal for 45 min, an **email** to the operator; another when signals return |
| Caught | the bot crashed or stuck, the service given up (D4), the host or its network down |
| Delay | at most about 2 h 15 min after the last good cycle (90 + 45 min: a normal restart's 17 to 30 min warm-up does not alert) |
| Sent | the request only; nothing about the account, the positions or the keys |
| The check's address | in a file on the host (`/etc/trading-bot/healthcheck.env`), pasted in the guided session; not in git |
| **The fall alerts** (topic 70, 2026-12-07) | after the liveness signal, the same timer reads the run's `fall.json` (the safety stop writes the account's fall every hour) and signals one check per level in `HC_FALL_ALERTS` (20 % and 30 %; 40 % added 2026-12-08, `06_live.md`; the same way, each category of `HC_ALERTS`, *broken* and *high exposure*, from the run's `alerts*.json`): `/fail` at or above the level, success below; healthchecks.io emails when a check goes down and when it comes back. Those checks: period and grace 1 day (the liveness check already catches a silent bot). Delay: at most about 15 min after the hour the fall crosses a level. Sent: "fail" or "success" only. Proof: `live_preparation/leverage_cap_proof/alerts_proof.py` |

Other channels (WhatsApp, Telegram) later, if email is not seen in time (the operator, 2026-12-04: "focus email, we
will see after").

| Option | Why not |
|---|---|
| The host emails the operator itself | a host that is down sends nothing: the worst case would be silent |
| An alert at every restart | a planned reboot would alert for nothing |
| A paid monitoring service | the free plan does this |

### D8. Seeing the state (decided)
One command, `status` (`deploy/trading_bot/status.py`, Python's standard library only), typed over SSH from the PC or the phone; it only reads, and
prints: the service (running since, restarts today), the run and its mode, the last cycle (hour, seconds after the
hour, age), cycles and hours missing since the start, the account's total, today's errors in the bot's log (`logs/portfolio_<MODE>.log`), the last
signal sent to healthchecks.io, disk and memory used, the alerts and the last replay proof (lines `Alerts`, `Replay proof`, `06_live.md`); then the run's `summary.md`. Used by the daily check (D11) and
after an alert.

| Option | Why not |
|---|---|
| A web page | open to the internet: one more thing to protect (D6 closes everything but SSH) |
| Reading the files by hand | several files; easy to miss one |
| The state sent hourly to an outside service | the account's information outside the host |

### D9. Updates (decided)
| What | Rule | Why |
|---|---|---|
| Debian's security fixes | installed automatically every day (`unattended-upgrades`, set by `install.sh`) | holes fixed without the operator |
| Rebooting after a fix that needs it | never automatic (`Automatic-Reboot "false"`); by the operator at a chosen time; `status` shows "reboot needed" | a reboot is a start from flat: 17 to 30 min blind, in `live` a round trip of fees |
| The bot's Python packages | never updated automatically: the pinned `requirements.txt` | another version could change decisions against the research |
| The bot's code | by the operator only (`03_operations.md`, case 8) | the operator decides what trades |

During the connectivity run: no reboot but the one tested (D11).

| Option | Why not |
|---|---|
| Automatic reboots | a start from flat at a time nobody chose |
| No automatic security fixes | the host exposed until someone thinks of it |
| Everything updated automatically | the bot changed without a decision |

### D10. The connectivity run's portfolio (decided)
| Point | Choice |
|---|---|
| Portfolio | v8 on the 21 coins where all 15 strategies were tested (`03_bot_parameters.md`, "Values, for later": the 14 fully tested and the 7 final coins), 315 instances; size 1; no `stop_fall`. May change later (the operator) |
| Its folder | `trading-bot/portfolios/v8_21coins/`, written by `live/tools/portfolio_from_research.py` (a new folder; nothing existing changes) |
| The account read | the operator's Kraken Futures account, **100 USD** on it (already there); read only (D5) |

**Why money on the account:** `paper` sizes each target from the account's total (`live/portfolio.py`, `scale`): with
0, every order is 0. The read-only key cannot move it.

**What 100 USD gives (measured, `04_hosting/rounding_small_accounts.py`, stage 3's rounding measure at small sizes;
v8's daily positions on the 21 coins, Kraken's steps of 2026-12-03):**

| Account | Each coin's slice | Rounding error / target | Targets rounded to 0 |
|---|---|---|---|
| 100 USD | 5 USD | 46 % | 52 % |
| 250 USD | 12 USD | 27 % | 33 % |
| 500 USD | 24 USD | 16 % | 21 % |
| 1,000 USD | 48 USD | 8 % | 12 % |
| 2,000 USD | 95 USD | 4 % | 6 % |

For the connectivity run this is enough: orders are computed, about half of them not zero. **For stage 6** at
100 USD, half of v8's targets could not be traded (the largest steps: ZEC 9.67 USD, BTC 5.39 USD): the amount, or the
number of coins, is stage 6's decision; this table is its input.

| Option | Why not |
|---|---|
| The 12-coin portfolio of stage 2's tests | less than what will trade |
| An empty account | every order 0 |
| `paper` pretending to hold money | a change to shared code for a test; the real account is simpler and more faithful |

### D11. The connectivity run: its checks and its pass condition (decided before it runs)
`paper` on the host, the portfolio and account of D10. Judged on connection, timing, records and restarts; never on
profit. **Duration:** the planned tests (check 8), then **24 consecutive hours without a fault**, covering one 00:00 UTC
(the daily scales and the daily strategies' decisions); one more day only if a check fails (the operator: "possibly one
day only", against the plan's 2 to 3 days, `00_plan.md`).

| # | Check | Passes if | Read from |
|---|---|---|---|
| 1 | Kraken reachable from the host | `python main.py live_check` answers, without then with the key | its output |
| 2 | The start | 315 of 315 instances warmed; no refusal | `session.json`, `run.log` |
| 3 | Every hour | 0 hours missing in the 24 h, outside the planned tests | `account.csv` |
| 4 | On time | every cycle decided within 60 s of its hour, the first after each start excepted (the warm-up; measured, reported) | `coins.csv`, `account.csv` (`decided_utc`) |
| 5 | The account read | one total per cycle (about 100 USD) | `account.csv` |
| 6 | The orders | 21 rows per cycle, `sent` false on every row; some orders not zero | `coins.csv` |
| 7 | Same decisions as the backtest | `live/proof/portfolio_proof.py RUN paper`: PASS for every session | its output |
| 8 | The planned tests, once each | **restart** (`systemctl restart`): a clean stop recorded, a new session from flat, its proof PASS; **reboot**: the bot back by itself; **crash** (`kill -9`): restarted within about 1 min; **a second process** by hand: refused by the lock; **the alert**: the service stopped about 2.5 h, the email received, then the "back up" email; **the bot's tests on the host** (`pytest tests/test_live_portfolio.py`): 28 passed, 8 skipped by their own rule (they need the research's price files, not on the host); **the safety stop and `SIGTERM`**: their tests rerun here on the exact version merged into `master` (36 of 36), and `SIGTERM` for real on the host by the restart and the reboot | the outputs, the emails |

**Pass:** 1 to 8 all pass. **A failure:** which check, why, the fix, that part run again.
**Measured and reported, not judged:** the warm-up time on the host, the cycle's duration, the memory at its peak, the
disk per day, the restarts, the decision delay of each first cycle after a start (the finding above).

**The daily check (the operator, about 2 minutes):** `status`, its output sent to the designer's session for reading.
**The end:** `systemctl stop` (a clean stop), then the proof and the report (a section of this card).

## Build (2026-12-04, branch `live-prep-hosting`, on master since; new files only, nothing existing changed)
| File | What | Proof | Not proven |
|---|---|---|---|
| `deploy/trading_bot/install.sh` | D3 to D9: packages, UTC and network time, user `bot`, sparse code at `/opt/trading-bot`, venv, `/etc/trading-bot/` templates (`kraken.env` and `healthcheck.env` 0640 root:bot), units, `ufw`, automatic security updates without reboot, the `status` command | run twice in a **Debian 13 container** (fresh, real `apt`, real `pip` on Python 3.13, real sparse clone from git): all 9 steps; a filled `kraken.env` and an edited `run.env` kept on the second run; owners and modes as specified; `shellcheck` clean; `bash -n` | `timedatectl`, `systemctl`, `ufw` were stubs (a container has no systemd): their effect (UTC, firewall rules, timer enabled, `Automatic-Reboot` read by apt) is untested; the real install on netcup is untested; the clone from GitHub with the deploy key is untested (the test cloned a local path) |
| `trading-bot.service` | D4 | `systemd-analyze verify` on the installed units in the container: no message. `StartLimitBurst=3` within `StartLimitIntervalSec=3600`: the first start counts, so the 3rd failure is not restarted (systemd.unit semantics, read, not run). The bot refused without a key as user `bot` with exit 1; SIGTERM during the warm-up (real `main.py`, fake Kraken): exit 0, `run.lock` removed | the restart limit, `kill -9`, reboot and `SIGTERM` by systemd: to be seen on the host (D11, check 8) |
| `healthcheck.sh`, `trading-bot-healthcheck.service`, `.timer` | D7 | against a local HTTP server: summary 0 min old: 1 request; 89 min: 1 request; 100 min: none; missing file, empty `HC_URL`: none; server down: exit 7 (the unit shows failed). `last_signal` written only after a success | the timer's firing and healthchecks.io itself |
| `status.py` | D8, read only | run on the simulated run (below): service line skipped (no systemd); last cycle, seconds after the hour, hours missing (one hour removed from a copy: "1 missing"), cycles, account, errors from the log, alert time, disk, memory, reboot flag, then `summary.md` | the systemd lines (`Active since`, `Restarts`) |
| `RUNBOOK.md` | the guided session, tests by day, daily check, phone, update, new run | not run by an operator | every Windows, netcup, Kraken, GitHub, healthchecks.io and Termius screen is described from knowledge, not seen |
| `portfolios/v8_21coins/` | D10, written by `portfolio_from_research.py v8` with the 21 coins | its 15 strategy configs are **byte-identical** to `v8_12coins/strategies/` (15 of 15 `cmp`); `portfolio.json` differs by the 9 added coins only | |
| `04_hosting/status_proof_run.py` | the simulated run used above | `portfolios/v8_21coins`, 315 of 315 instances warmed, 4 cycles on a simulated clock (local hourly files), account 100 | |

**Proofs with counts.** Bot suite `tests/test_live_portfolio.py`, unchanged code: 36 passed (full repository). On the host's code set: 28 passed, 8 skipped (their own skipif: research price files absent).

**The review (2026-12-04, the operator's go "Yes, go for both clean-ups"), against the standards (simple, reusable, structured, clean, standard):**
| # | Built | Changed to | Proof |
|---|---|---|---|
| 1 | the host's code: a list of 11 paths grown test by test (the bot, the recorder, a research config folder, the research windows file, four price files, `coverage.yaml`); one test deselected by name in the runbook | **one rule**: what the bot needs to run (`trading-bot/` without `local_data/`, `strategy-research/tools/recorder/`, `deploy/`): 22 MB; no test named | on exactly that set (a sparse worktree): a 21-coin paper launch on a simulated clock, 315 of 315 instances warmed, 2 cycles decided 3 s after the hour, 1.0 GB peak; `portfolio_proof.py RUN paper`: 84 of 84 records identical, 0 hours missing, PASS; the suite 28 passed, 8 skipped; a shallow sparse clone of this branch from GitHub with that rule: 22 MB of files, 0.41 GB of git records |
| 2 | `status.sh`: a shell script with a Python program inside it | **`status.py`**, one language, the standard library only | its output compared with `status.sh`'s on the same runs: identical lines (a missing hour, a late cycle, an error line, the alert time) except the disk line's units (GB instead of df's G) |

**Findings that changed the build (what the host really needs):**
- The bot imports `strategy-research/tools/recorder` (`data/fetchers/whale_footprint_fetcher.py`): without it `main.py` fails at start (`No module named 'recorder'`); it is in the host's code set.
- The bot's log is not `live_runs/<run>/run.log` (no such file exists in `paper`): it is `trading-bot/logs/portfolio_paper.log` (warnings and errors, UTC lines; in `live`, `portfolio_live.log`); `status` reads that one.
- `git` refuses the root-owned `/opt/trading-bot` for user `bot`, so the session's commit record would have been empty: `install.sh` sets `safe.directory` (checked: after, `git rev-parse` works as `bot`).
- The alert's timer is `OnCalendar=*:00/15` (every quarter hour).

**Departures from the specification:** the log file above (not `run.log`); the code set (the recorder added: the bot imports it); `systemctl enable --now trading-bot` is a runbook step, not done by `install.sh` (the bot is not started before the key); `MPLCONFIGDIR` added to the unit (matplotlib warns about the missing home folder of `bot`).

**Not tested end to end:** `install.sh` after the review's change of its code-set line (the set itself proven by a clone from GitHub, above; the container run was before the change); the whole chain on a real netcup Debian 13 (systemd, firewall, timer, reboot); GitHub access with the deploy key; Kraken from the host (`live_check` there is check 1); the alert email. All are D11 checks on the host.

## The connectivity run (log)
| When (UTC) | What | Read |
|---|---|---|
| 2026-12-06 | the guided install on the netcup host (Debian 13.8): `ops` with SSH keys (PC, phone), the deploy key, `install.sh` 9/9, the clock UTC and synchronised, password and root logins off (checked: `Permission denied (publickey)`) | the operator's outputs |
| 14:20, 14:22 | **check 1 passed**: `live_check` from the host, without then with the read-only key (restricted to the host's IPv4 address): BTC's completed hourly candles, the account read, **104.63 USD**, an open BTC position of **0.0001** (the operator's, left on purpose: `paper` computes its orders against it) | its output |
| 14:24:42 | the service started, run `connectivity_v8_21coins` | `status` |
| 14:27 to 14:35 | **the run refused to start, 3 times, then the service stopped** ("Start request repeated too quickly"): `data missing`, the 12 strategies on **FETUSD**, "no candles from the exchange from" their warm-up's start. D4's limit seen for real: 3 starts in the hour, then `failed` | `journalctl -u trading-bot` |

| 15:19:43 | after `git pull` of `master` (`4f47eb71fa5`) and `run.env` changed: the service restarted, run `connectivity_v8_20coins` | `status` |
| 16:00 | **first cycle**: 300 of 300 instances warmed, no refusal (check 2); decided 20 s after the hour (the first after a start: not judged, check 4); account read **104.67 USD** (check 5); 20 coins, 1 order not zero (BTC `-0.0001`, against the operator's position), 0 sent (check 6); memory 1.3 GB of 3.9 GB used on the host | `status` |
| 16:30 | the alert's first signal, sent by the timer | `status` |
| evening | netcup's web console opened from the phone: the login prompt (the backup way in works) | screenshot |
| evening | **T-a** a second process by hand: `FATAL ERROR: run 'connectivity_v8_20coins' is already running (process 22198); one process per run` (check 8, the lock). **T-b** the bot's tests on the host: **28 passed, 8 skipped** in 2.1 s (check 8) | their outputs |

| 17:00 to 19:00 Paris | cycles 2 and 3 of session_01: decided 16 to 20 s after the hour (check 4), 0 missing, account 104.68 | `status` |
| 18:39:50 | **T-d, the crash** (`systemctl kill -s KILL`): the service restarted the bot by itself at **18:40:50** (60 s, D4), `Restarts 1`, session_02. Its warm-up ended just after 19:00 UTC, so its first cycle was 20:00 UTC (the 19:00 hour: a planned gap) | `status` |
| 20:00 | session_02's first cycle; **the first targets not zero**: SUI 0.67 → order 1 (step 1), UNI 0.077 → order 0.1 (step 0.1); 0 sent | `status` |
| 20:01 | **T-e, the reboot** (`sudo reboot`): the bot stopped cleanly on the host's `SIGTERM` (its summary: "Stopped: the records closed; the closing orders recorded, not sent"), and came back by itself at boot at **20:02:51**, `Restarts 0`, session_03: the clean stop and `SIGTERM` seen for real (check 8) | `status` |

| 20:06 | **T-f started**: the service stopped (session_03 was still warming up: nothing to close; `inactive`, result success); a one-off timer starts it again at **22:35 UTC** (`systemd-run --on-calendar`), after the alert should have fired (~22:30 UTC); the daily cycle at 00:00 UTC kept | `status`, `systemctl list-timers` |
| evening | **check 7 on Kraken's real candles**: `portfolio_proof.py` on a copy of the run without session_03 (stopped in its warm-up): **P1 decisions (paper): 80 of 80 records identical** (sessions 01 and 02). Its timing part stopped on two faults of the proof script found here (below); timing and completeness read from `status`: every cycle 16 to 20 s after its hour, 0 hours missing within a session | its output |

| 22:30 / 23:30 Paris | **T-f, the alert**: the last signal at 22:30:23 UTC; healthchecks.io's **DOWN email at 23:30:23 Paris**, received in the inbox | the operator's email |
| 22:35:33 | the one-off timer started the service (**T-c**, a start from flat): session_04, launched 22:35:37; **warmed at 23:12:42: 37 min** (20 min in the afternoon) | `status`, `stat session.json` |
| 23:15 | the first signal after the warm-up: healthchecks.io's **UP email at 00:15:29 Paris** ("the downtime lasted 45 minutes") | the operator's email |
| 2026-12-07 00:00 to 08:00 | session_04's first cycles: **the daily cycle at 00:00 UTC** (01:00 Paris), then every hour, 9 cycles, 0 missing, 0 late (16 s), 0 errors, account 104.83 USD; at 08:00 **16 of 20 orders not zero** (a short on most coins: Monday's daily decisions), 0 sent | `status` |
| 08:45 | the replay proof on session_04 while it runs: **0 records**: an instance writes its `record.csv` at its session's stop (`live/instance.py`, `stop`; since 2026-12-08 whenever it decides, `06_live.md` case 5); the proof of session_04 is therefore made after its stop. (Session_02's 80 records were its hourly and 4-hour instances, 4 strategies × 20 coins: its daily ones had no bar closed after their cut-off) | its output |

| 2026-12-08 09:00 | session_04's last cycle: **34 cycles since 00:00 UTC on 2026-12-07, 0 missing, 0 late (16 s), 0 errors**, both daily cycles; the account **538.61 USD** (the operator added about 434 USD and closed the BTC position: the next 00:00 set the scales from the new total, `03_operations.md` case 10) | `status` |
| 09:03 | **the end**: `systemctl stop`: a clean stop (`inactive`, result success; "Stopped: the records closed") | `status` |
| 09:05 to 09:25 | **check 7 on the whole night: `portfolio_proof.py` on session_04, current code (`4f47eb71fa5`): P1 decisions (paper): 300 of 300 records identical** | its output |

**The cause (measured from here on Kraken's public candles, 2026-12-06):** Kraken Futures' FET perpetual (`PF_FETUSD`) has
**a hole of several months in 2024** (19,710 hourly candles since 2024-04-17, against 23,112 for every other coin of the
21; the research's own FET file has none). The bot's download (`live/kraken.py`, `fetch_completed_candles`) stops at the
first empty page of 2,000 hours, so the history ends at the hole and the warm-up is not covered: the refusal of
`02_warm_up.md`, as specified. The other 20 coins: no hole over the 2.6 years of warm-up.

**Decided (the operator, "go"):** the connectivity run on v8 without FET, **20 coins, 300 instances**
(`trading-bot/portfolios/v8_20coins/`, written by `portfolio_from_research.py v8`; its 15 configs byte-identical to
`v8_21coins`'; the 15 strategies built on it), run `connectivity_v8_20coins`.

**Findings for later:**
- **FET** cannot be traded on Kraken Futures as the research tested it while that hole is inside its warm-up: an input
  of stage 6's choice of coins.
- **The download stops at a hole longer than 2,000 hours** instead of going past it: here all 12 FET strategies were
  refused, even those whose warm-up starts after the hole. Going past it would not let FET run (its 962-day strategy
  cannot warm; the run refuses on any instance not warmed), so it is not a fix of its own: the question is which coins
  can trade (topic 65, `strategy_designer_v2/steps_cards/topics/65_coin-eligibility-live-history.md`, part of F4).
- **`install.sh` sets the deploy key (`core.sshCommand`) after its first fetch** (`sparse-checkout set`), and the
  runbook's clone passes the key for the clone only: the first fetch failed (`Permission denied (publickey)`); worked
  around on the host by setting `core.sshCommand` first. Fixed since: `install.sh` sets it before `sparse-checkout set`.
- The runbook's commands that start Python by hand (T-a) print a matplotlib warning about `/nonexistent` (the unit sets
  `MPLCONFIGDIR`; a hand-run command does not): harmless; to fold into the same runbook fix.
- **The proof script** (`live/proof/portfolio_proof.py`, shared code) had two faults the simulated clock never showed:
  a session stopped during its warm-up (no `session.json`) stopped the proof; the real clock's fractions of a second
  on a stop's row left the time columns unread (`TypeError` in the timing check). Both fixed on the branch
  (`cf2f315f9e0`: proven, PASS 84 of 84 on a run with such a session, the old script stopping on it; `c4a80947ec8`:
  checked on a file shaped as the host's); with both, `tests/test_live_portfolio.py` 36 passed and the whole bot suite
  **1,735 passed, 16 skipped, 0 failed**, the same counts as after stage 3; both commits are on master.
- The web console shows lines `systemd-ssh-generator: Failed to query local AF_VSOCK CID`: Debian looking for a link some
  virtual machines have; none on netcup; harmless.

## Report (2026-12-08)
**The question:** does a `paper` run on the host connect, read prices on time, record its orders and survive a restart?
**Yes: every check met (2026-12-06 to 2026-12-08, the connectivity run passed).**

| Check (D11) | Pass if | Result |
|---|---|---|
| 1 Kraken from the host | `live_check` without, then with the key | **met**: candles read; with the read-only key (restricted to the host's IPv4) the account 104.63 USD |
| 2 The start | all instances warmed, no refusal | **met** on 20 coins (300 of 300); on 21 coins the run refused (FET's hole, as specified) |
| 3 Every hour | 0 hours missing in the 24 h | **met**: session_04, 34 cycles (from 00:00 UTC on 2026-12-07 to 09:00 UTC on 2026-12-08), 0 missing; the hours of the planned tests apart |
| 4 On time | within 60 s, the first after a start excepted | **met**: 16 to 20 s after the hour; 0 late in 34 cycles |
| 5 The account | one total per cycle | **met**: 104.64 to 104.70 USD |
| 6 The orders | 20 rows a cycle, none sent, some not zero | **met**: BTC −0.0001 (the operator's position), SUI 1, UNI 0.1; 0 sent |
| 7 Same decisions | the replay proof PASS | **met** on Kraken's real candles: 80 of 80 (sessions 01, 02) and **300 of 300** (session_04, the 34 hours, both daily cycles) |
| 8 Tests | each once | lock, the bot's tests (28 passed, 8 skipped), crash (back in 60 s), reboot (clean stop, back at boot), the alert (DOWN email 23:30:23, UP 00:15:29 Paris), a start from flat by a timer: **met** |

**Measured on the host (not judged):** warm-up 20 min in the afternoon, 37 min at night (17 here); memory about 1.3 GB used on the host with the bot
warmed (1.0 to 1.1 GB for the bot); disk 2.6 GB of 66 GB; cost 9.58 EUR a month.

**Faults found and fixed on the branch (on master since):** `install.sh`'s deploy key set after its first
fetch; the runbook's hand-run commands; the proof script on a session stopped in its warm-up and on the real clock's
fractions of a second. **Findings for later:** FET's 139-day hole on Kraken Futures (stage 6's coins: topic 65, a coin eligible only if its
live history covers the longest warm-up); at 100 USD half of v8's targets round to zero (D10's table, stage 6's amount).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-04 | D1: Hetzner Cloud, Germany | the operator | "Yes, Hetzner Germany, go to D2" (OVHcloud's European stock out; a known but 4 to 5 times dearer name not needed) |
| 2026-12-04 | D2: 2 vCPU, 4 GB, 40 GB | the operator | "Ok." |
| 2026-12-04 | D2 reopened on the real prices: CPX22, 4 GB, Nuremberg, 21.59 EUR a month (Cost-Optimized unavailable) | the operator | "Yes ubuntu-4gb-hel1-1 with 22" (CPX22's memory checked on the form) |
| 2026-12-04 | D1 and D2 changed: netcup, Europe, VPS 500 G12.5 (4 GB), 9.58 EUR a month; ordered | the operator | the reviews and terms read; Hetzner's price (21.59 EUR) "4 times what we planned"; the order placed |
| 2026-12-04 | D3: Debian 13, one install command in a guided session, a read-only GitHub key, the phone as backup | the operator | "Yes" |
| 2026-12-04 | D4: systemd service, restarted after a crash at most 3 times an hour, then an alert | the operator | "Yes" |
| 2026-12-04 | D5: a read-only Kraken Futures key in a protected file on the host | the operator | "Yes" |
| 2026-12-04 | D6: SSH keys only, passwords off after the key is checked, firewall closed to everything in but SSH | the operator | "Yes, you will help me right to do all after ?" |
| 2026-12-04 | D7: a dead man's switch at healthchecks.io, by email; other channels later | the operator | "Yes, focus email, we will see after for other" |
| 2026-12-04 | D8: one command, `status`, read only | the operator | "Yes" |
| 2026-12-04 | D9: security fixes automatic, reboots by hand, packages and code never automatic | the operator | "Yes" |
| 2026-12-04 | D10: v8 on 21 coins, size 1, no stop; the Kraken Futures account with 100 USD | the operator | "Yes 21 coins for now. We would possibly change after. 100usd at start. It is already ther" |
| 2026-12-04 | D11: the 8 checks and the pass condition; the tests, then 24 h without a fault (one day, not 2 to 3) | the operator | "Ok D11, but possibly one day only" |
| 2026-12-04 | The review's two clean-ups: the host's code by one rule (what the bot runs, 22 MB); `status` in one language; D11 check 8: the safety stop's and `SIGTERM`'s tests rerun here on the merged version, `SIGTERM` for real on the host by the restart and the reboot | the operator | "Yes, go for both clean-ups" |
| 2026-12-06 | D10 changed: the connectivity run on 20 coins (FET out: Kraken Futures' FET history has a hole of several months in 2024) | the operator | "go" |
