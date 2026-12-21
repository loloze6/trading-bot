# Runbook: the host, the guided session and the connectivity run

For the operator. Everything here follows `live_preparation/04_hosting.md` (D1 to D11). You do not need to know Linux:
each step is **one command to copy**, then **what you should see**. If what you see is different, **stop and send the
screen to Claude** (text, or a screenshot with the secrets hidden).

**Rules that never change**
- A **secret** (the Kraken key and its secret, the root password, a private SSH key) is never typed on a command line,
  never pasted in a chat, never sent by email. Public things (the host's address, a *public* SSH key, the output of
  `status`) are fine to send.
- Marker 📤 = "send this output to Claude" (in the guided session, in the session where Claude is waiting).
- Times: the host and its files use **UTC**. Paris is UTC + 1 hour in winter (UTC + 2 in summer). `status` prints both.

**Words**
| Word | Meaning |
|---|---|
| **The host** | the rented machine (netcup) the bot runs on, always on |
| **SSH** | a way to type commands on the host from your PC or phone, through a secure connection |
| **A key pair** | two files: a *public* half (a lock, fine to share) and a *private* half (the key, never leaves your device) |
| **root** | the host's all-powerful account; we use it only at the start |
| **`ops`** | the administrator account you create here; it uses `sudo` (= "do this one command with full power") |
| **`bot`** | the account the bot runs under; it has no administrator power |
| **Service** | the bot started and watched by the host itself: it starts at boot and restarts after a crash |
| **nano** | a small text editor in the terminal. Save: `Ctrl+O` then `Enter`. Quit: `Ctrl+X`. Paste: right-click (PowerShell) |

Where each command runs: **[PC]** = in PowerShell on your Windows PC; **[host]** = after you are logged in to the host.
`HOST_IP` below = the address netcup gave you (four numbers like `203.0.113.10`): replace it each time.

---

## Part 0. Before the guided session (about 40 minutes)

### 0.1 The Kraken key (read only)
1. Kraken **Futures** website (futures.kraken.com), logged in → your name → **Settings** → **API keys** → **Create key**.
2. Permissions: **read only** ("General API: Read only"); **Withdrawal: no access**. Nothing else ticked.
3. If the form offers **IP allowlist / restrict to an address**: leave it empty for now; after the install you can add
   the host's address (Claude will tell you when).
4. The site shows two long texts: the **key** and the **secret** (the secret is shown once). Save both in your
   **password manager**. Do not send them to anyone.

You should see: the key in Kraken's list, "read only". If the form looks different: send Claude a screenshot **with the secret hidden**.

### 0.2 The alert (healthchecks.io)
1. healthchecks.io → create a free account.
2. **Add check**: name `trading-bot`; **Period 15 minutes**; **Grace time 45 minutes**.
3. **Integrations**: email = your address (it is there by default). Keep "notify when it goes up again" on.
4. On the check's page copy its **ping URL** (looks like `https://hc-ping.com/xxxxxxxx-...`). Save it in the password manager.

You should see: the check with status "New" (grey). It turns green when the host sends its first signal (step 1.11).

### 0.3 Install Debian 13 on the netcup server
1. netcup **Server Control Panel** (servercontrolpanel.de) → your server → **Media** → **Images** → choose **Debian 13** →
   install ("reinstall"). Choose a **root password** when asked (or read the one in netcup's email) and put it in the password manager.
2. Wait until the panel says the server is running (a few minutes). Note the server's **IPv4 address** (this is `HOST_IP`).

If the panel's screens differ from this text: send Claude a screenshot.

---

## Part 1. The guided session (about 2 hours, plus waiting)

### 1.1 First login [PC]
Open PowerShell (Start menu → "PowerShell").
```
ssh root@HOST_IP
```
First time it asks "Are you sure you want to continue connecting?": type `yes` and Enter. Then the root password.

You should see: a line ending with `root@...:~#`. You are on the host. 📤 Type `cat /etc/debian_version` and send the answer (it should start with `13`).

### 1.2 Your SSH key on the PC [PC]
Open a **second** PowerShell window (keep the first one open).
```
ssh-keygen -t ed25519 -C "operator-pc"
```
Press Enter three times (default place, no passphrase: simplest; the private half stays on this PC). Then show the public half:
```
type $env:USERPROFILE\.ssh\id_ed25519.pub
```
You should see: one line starting `ssh-ed25519 AAAA...` and ending `operator-pc`. Select it and copy it (right-click). This is public: not a secret.

### 1.3 The administrator account `ops`, and a new root password [host, in the first window, as root]
```
apt-get update && apt-get install -y sudo
```
```
adduser ops
```
It asks for a password (choose a long one, save it in the password manager: `sudo` will ask for it) and some details (press Enter for each).
```
usermod -aG sudo ops
```
```
install -d -m 700 -o ops -g ops /home/ops/.ssh
```
```
nano /home/ops/.ssh/authorized_keys
```
Paste the public key line from 1.2 (right-click), then `Ctrl+O`, `Enter`, `Ctrl+X`. Then:
```
chown ops:ops /home/ops/.ssh/authorized_keys && chmod 600 /home/ops/.ssh/authorized_keys
```
Change root's password (the one in netcup's email may have travelled by email):
```
passwd
```
Type a new long password twice; save it in the password manager. It is used only by netcup's web console (the backup way in).

You should see: `password updated successfully`.

### 1.4 Check the key works, in a second window [PC]
In the **second** PowerShell window:
```
ssh ops@HOST_IP
```
You should see: **no password asked**, a line ending `ops@...:~$`. Then:
```
sudo whoami
```
It asks `ops`'s password, then prints `root`. 📤 Send what you see. **Do not close the first window yet.**

From now on use this second window ("ops") for everything. You may close the first (root) window.

### 1.5 The bootstrap: a read-only key for GitHub, then the code [host, as ops]
The repository is private, so the host needs its own **read-only key**. Make it, then give its public half to GitHub.
```
sudo apt-get update && sudo apt-get install -y git
```
```
sudo mkdir -p /etc/trading-bot
```
```
sudo ssh-keygen -t ed25519 -N "" -C "trading-bot host, read only" -f /etc/trading-bot/deploy_key
```
```
sudo cat /etc/trading-bot/deploy_key.pub
```
You should see: one line `ssh-ed25519 AAAA... trading-bot host, read only`. Copy it.

In your browser: GitHub → repository `loloze6/trading-bot` → **Settings** → **Deploy keys** → **Add deploy key**. Title `netcup host`; paste the line; **leave "Allow write access" UNCHECKED**; **Add key**.

Then fetch the code (a light copy: only what the host needs):
```
sudo git clone --config core.sshCommand="ssh -i /etc/trading-bot/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" --depth 1 --filter=blob:none --sparse --branch master git@github.com:loloze6/trading-bot.git /opt/trading-bot
```
```
sudo git -C /opt/trading-bot sparse-checkout set --no-cone /deploy/
```
```
ls /opt/trading-bot/deploy/trading_bot
```
You should see: `RUNBOOK.md  healthcheck.sh  install.sh  status.py  trading-bot-healthcheck.service  trading-bot-healthcheck.timer  trading-bot.service`.
(If `git clone` says "Permission denied (publickey)": the key was not added in GitHub yet, or write access was ticked. If
`ls` shows nothing: `master` does not yet hold the install files: tell Claude, who must get them merged first.) 📤

### 1.6 The install [host]
```
sudo bash /opt/trading-bot/deploy/trading_bot/install.sh
```
It takes 5 to 10 minutes (it downloads the Python packages). It is safe to run again if it stops.
You should see: nine lines `== 1/9 ...` to `== 9/9 ...` and at the end `Installed. The bot is NOT started.` 📤 Send the last 30 lines.

It has: set the clock to UTC with network time, created the `bot` account, installed the bot's Python packages, created the three
settings files in `/etc/trading-bot/`, installed the service and the alert timer, closed the firewall to everything but SSH, and turned
on the daily security updates (never an automatic reboot).

Check the clock:
```
timedatectl
```
You should see: `Time zone: UTC` and `System clock synchronized: yes`.

### 1.7 Paste the Kraken key [host]
```
sudo nano /etc/trading-bot/kraken.env
```
The file has two lines. After each `=` paste the value from your password manager (right-click). **No quotes, no spaces.**
```
KRAKEN_FUTURES_API_KEY=<paste the key here>
KRAKEN_FUTURES_API_SECRET=<paste the secret here>
```
`Ctrl+O`, `Enter`, `Ctrl+X`. Check the file is protected (this does **not** print the key):
```
ls -l /etc/trading-bot/kraken.env
```
You should see: `-rw-r----- 1 root bot ... kraken.env`. 📤 (send this line only; never the file's content.)

### 1.8 Can the host reach Kraken? (check 1 of the test plan) [host]
Without the key first (the file's values are not read by this command):
```
sudo -u bot bash -c 'export MPLCONFIGDIR=/tmp/matplotlib-bot; cd /opt/trading-bot/trading-bot && ../venv/bin/python main.py live_check --symbol BTCUSD'
```
You should see: `instrument: BTCUSD -> PF_XBTUSD`, four hourly candles, and `key found: no`. 📤

Then with the key (it reads the key from the protected file; nothing is typed on the line):
```
sudo -u bot bash -c 'set -a; . /etc/trading-bot/kraken.env; set +a; export MPLCONFIGDIR=/tmp/matplotlib-bot; cd /opt/trading-bot/trading-bot && ../venv/bin/python main.py live_check --symbol BTCUSD'
```
You should see: the same, then `key found: yes` and `account total (USD): about 100.00; position BTCUSD: 0.0`. 📤
(If it says an authentication error: the key or secret was pasted wrongly; do 1.7 again. If it says the country or the
address is refused: tell Claude.) If Kraken's form offered an IP restriction, now add `HOST_IP` to the key (0.1, step 3).

### 1.9 The alert's address [host]
```
sudo nano /etc/trading-bot/healthcheck.env
```
Make the line read `HC_URL=` followed by the ping URL from 0.2 (no quotes). Save and quit as before.

The fall alerts (topic 70), for a run whose portfolio has `stop_fall`: at healthchecks.io, add two checks named
"fall 20 %" and "fall 30 %", each with period 1 day and grace 1 day, email on; copy their ping URLs. Then in the same
file make the line read `HC_FALL_ALERTS=0.20=` the first URL, a comma, `0.30=` the second URL (no quotes, no spaces):
`HC_FALL_ALERTS=0.20=https://hc-ping.com/...,0.30=https://hc-ping.com/...`. Empty: no fall alert.

For live (stage 6, `live_preparation/06_live.md`), three more checks, made the same way (period 1 day, grace 1 day,
email on):
- "fall 40 %": it goes down when **the safety stop acts**. Add it at the end of the same line: `,0.40=` and its URL.
- "broken" and "high exposure": a new line in the same file (no quotes, no spaces):
  `HC_ALERTS=broken=https://hc-ping.com/...,high_exposure=https://hc-ping.com/...`. Empty: none.
  *Broken*: a position still open after a stop (Kraken refused the closing orders 4 times), the positions far from
  the bot's targets for 2 hours in a row, or a decision different from the engine in the daily replay proof (every
  day at 00:20 UTC, by itself). *High exposure*: the cap acted (the strategies wanted more than 3 times the
  account; the bot shrank its positions and goes on).
Check that the line is there without showing its URLs: `sudo grep -c '^HC_ALERTS=broken=' /etc/trading-bot/healthcheck.env` prints `1`.

### 1.10 The run's settings and the start [host]
```
cat /etc/trading-bot/run.env
```
You should see: `RUN_NAME=connectivity_v8_20coins`, `PORTFOLIO=portfolios/v8_20coins/portfolio.json`, `MODE=paper`. Leave them.
(`MODE=live` cannot be started by this service: the bot refuses `live` without a flag the service never passes.)

Start it, and make it start by itself at every boot:
```
sudo systemctl enable --now trading-bot
```
Now the bot **warms up for about 17 minutes** (it feeds its 300 instances their history; no decision before). To watch:
```
status
```
You should see: `Service  trading-bot: active`, the run name, and `no cycle recorded yet (the warm-up takes about 17 minutes)`.
Memory used rises to about 1.1 GB during the warm-up: normal. 📤

### 1.11 After about 20 minutes: the first cycle and the first alert signal [host]
Wait for the next full hour plus a minute (the first cycle is decided a few seconds after each hour). Then:
```
status
```
You should see: `Last cycle  hour ...:00, decided 3 s after the hour`, `Cycles 1`, `Account total` about 100, `Errors today 0`, and the
run's summary table below (20 coins). 📤

Send the alert signal by hand to test it:
```
sudo systemctl start trading-bot-healthcheck.service && journalctl -u trading-bot-healthcheck -n 3 --no-pager
```
You should see: `signal sent (summary.md 0 min old)`. On healthchecks.io the check turns **green**. (The timer then does it every 15 minutes by itself.) 📤

### 1.12 Close the doors: SSH keys only (D6) [host]
Only now, and only because 1.4 worked. **Keep your current window open until the end of this step.**
```
sudo nano /etc/ssh/sshd_config.d/00-trading-bot.conf
```
Type these three lines (the `00-` name makes them win over the others):
```
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
```
Save and quit. Check the file is valid, then apply:
```
sudo sshd -t && sudo systemctl reload ssh && sudo sshd -T | grep -Ei "^(passwordauthentication|kbdinteractiveauthentication|permitrootlogin) "
```
You should see: no error, then `passwordauthentication no`, `kbdinteractiveauthentication no`, `permitrootlogin no`.

Test in a **third** PowerShell window:
```
ssh ops@HOST_IP
```
You should see: you get in without a password. Then in the same window test that passwords are really refused:
```
exit
```
```
ssh -o PubkeyAuthentication=no ops@HOST_IP
```
You should see: `Permission denied (publickey)`. 📤

**If the first test fails** (you cannot get in): do not panic; your older window is still open. Fix there (`sudo rm /etc/ssh/sshd_config.d/00-trading-bot.conf && sudo systemctl reload ssh`) and tell Claude. If you are locked out of every window: netcup's panel → your server → **Screen / Console** (web console), log in as `root` with the root password from 1.3, and do the same `rm`.

### 1.13 The phone (Termius) [phone]
1. Install **Termius** (Android). Open it → **Keychain** → **+** → **Generate key** (type ed25519, name `phone`). Open the key → **Copy public key**.
2. Send that public key line to your PC (a message to yourself): it is public.
3. On the PC, in the ops window: `nano ~/.ssh/authorized_keys`, go to the end, add a new line, paste the phone's public key, save and quit.
4. In Termius: **Hosts** → **+** → address `HOST_IP`, username `ops`, key `phone`. Connect.

You should see: `ops@...:~$` on the phone. Type `status`. 📤 (a screenshot is fine). If a Termius screen differs from this text, send Claude a screenshot.

Also test the backup way once: on the phone's browser, netcup Server Control Panel → your server → **Screen / Console** → you see a login prompt (do not log in unless needed).

### End of the guided session
The bot runs by itself. From here: the planned tests (Part 2), the daily check (Part 3).

---

## Part 2. The tests, day by day (D11, check 8)

The run must also pass: 0 hours missing, 300 of 300 instances warmed, each cycle decided within 60 s of its hour, 20 rows a
cycle with nothing sent, the proof PASS. Claude reads `status` for that. Do the tests **one by one, at least 1 hour apart** (the
service allows 3 starts an hour; each test below is a start). If you ever see `start-limit-hit`:
`sudo systemctl reset-failed trading-bot && sudo systemctl start trading-bot`.

Each test: **do the command, wait for the bot to be back (about 20 minutes: the warm-up), type `status`, send it to Claude** 📤.
A start is blind for 17 minutes, so one hour is missing after each: normal and counted as planned.

### Day 1 (the evening of the session): tests that do not stop the bot
**T-a. A second process by hand is refused (the lock):**
```
sudo -u bot bash -c 'set -a; . /etc/trading-bot/run.env; . /etc/trading-bot/kraken.env; set +a; export MPLCONFIGDIR=/tmp/matplotlib-bot; cd /opt/trading-bot/trading-bot && ../venv/bin/python main.py run_portfolio --portfolio $PORTFOLIO --run $RUN_NAME --mode paper'
```
You should see (after a few seconds): `FATAL ERROR: run 'connectivity_v8_20coins' is already running (process NNNN); one process per run`. The real bot is not disturbed: `status` still says active. 📤

**T-b. The bot's tests, on the host** (about 1 minute; the bot keeps running; they use their own copies in `/tmp`):
```
cd /opt/trading-bot/trading-bot && ../venv/bin/python -m pytest -q -p no:cacheprovider tests/test_live_portfolio.py
```
You should see: `28 passed, 8 skipped` (any `failed` is not a pass). The 8 skipped need the research's price files,
which are not on the host; among them the safety stop's and `SIGTERM`'s tests, which Claude ran on the exact version
the host runs, before the install. `SIGTERM` is also tested for real below (T-c, the restart; T-e, the reboot). 📤

### Day 2: the tests that stop the bot (about 6 hours, spread out)
**T-c. A restart (clean stop, new start from flat):**
```
sudo systemctl restart trading-bot
```
Wait 20 minutes, then `status`. You should see: `Active since` a few minutes ago, a new session (`session_02`). 📤
Then the proof for the first session (the clean stop is recorded in its summary):
```
sudo -u bot bash -c 'set -a; . /etc/trading-bot/run.env; set +a; export MPLCONFIGDIR=/tmp/matplotlib-bot; cd /opt/trading-bot/trading-bot && ../venv/bin/python live/proof/portfolio_proof.py live_runs/$RUN_NAME paper'
```
It takes about 12 minutes (it replays every decision). You should see: lines for each check and a last line `PASS`. 📤

**T-d. A crash (`kill -9`: the bot is killed without a chance to stop):**
```
sudo kill -9 $(systemctl show -p MainPID --value trading-bot)
```
Then 1 minute later:
```
systemctl status trading-bot --no-pager | head -5
```
You should see: `active (running)`, `since` less than 2 minutes ago (the service restarted it after 60 s). `status` shows `Restarts 1`. 📤

**T-e. A reboot (the bot comes back by itself):** choose a quiet moment.
```
sudo reboot
```
Wait 3 minutes, log in again (`ssh ops@HOST_IP`), then `status`. You should see: `Service trading-bot: active`, `Active since` a few minutes ago.
Then 20 minutes later `status` again: a new cycle. 📤

**T-f. The alert (the bot stopped about 2.5 hours; you get the email):**
Note the time (Paris). Then:
```
sudo systemctl stop trading-bot
```
You should see: `status` says `inactive`; the summary says "Stopped". The alert timer keeps signalling for 90 minutes (the summary was just
written), then stops; healthchecks.io emails you about **2 hours 15 minutes to 2 hours 30 minutes** after the stop ("trading-bot is DOWN").
When you have the email (note its time, 📤 tell Claude), restart:
```
sudo systemctl start trading-bot
```
About 20 minutes later (the warm-up, then the next signal) you get the second email, "trading-bot is UP".

### Day 3: the clean 24 hours
Leave it alone for **24 hours in a row, covering one 00:00 UTC (01:00 Paris in winter)**. Do the daily check (Part 3) in the
morning and the evening. If a check fails, Claude says which and why; the clean 24 hours start again after the fix.

### The end of the run
```
sudo systemctl stop trading-bot
```
Wait for `status` to say `inactive` (up to a minute: the clean stop closes the records). Then the proof of every session:
```
sudo -u bot bash -c 'set -a; . /etc/trading-bot/run.env; set +a; export MPLCONFIGDIR=/tmp/matplotlib-bot; cd /opt/trading-bot/trading-bot && ../venv/bin/python live/proof/portfolio_proof.py live_runs/$RUN_NAME paper'
```
You should see: `PASS` as the last line. 📤 Also send: `status`, and
```
cat /opt/trading-bot/trading-bot/live_runs/connectivity_v8_20coins/session_*/session.json | grep -E "launched_utc|instances|commit"
```
Then leave the service **stopped** unless Claude says otherwise. (Do not delete the host yet: stage 5 and 6 come after the report.)

---

## Part 3. The daily check (about 2 minutes)
```
status
```
Send the whole output to Claude 📤. What you look at yourself:
| Line | Good |
|---|---|
| `Service` | `active`; `Restarts` 0 (except on test days) |
| `Last cycle` | less than 1 h 05 min ago, decided about 3 s after its hour |
| `Cycles` | no hours missing (outside the planned tests) |
| `Errors today` | 0 |
| `Last alert signal` | less than 20 minutes ago |
| `Broken`, `High exposure` | `none (at <the last hour>)` |
| `Replay proof` | checked today at 00:20 UTC, `identical` |
| `Reboot needed` | `no` (if `YES`: do not reboot during the run; tell Claude) |

If the email "trading-bot is DOWN" arrives: log in (PC or phone), type `status`, send it to Claude. Nothing else is urgent: in
`paper` nothing is traded. **In `live`**: also open Kraken's app and look at the open positions; if the bot is not back
within the hour, close them there.

**In `live`, the rules** (`06_live.md`):
- The Kraken Futures account belongs to the bot alone: no position by hand, no other trading on it.
  A position opened by hand on any perpetual is closed by the bot at its next start.
- After any stop that should leave the account flat (`systemctl stop`, the safety stop), check in Kraken's app that no
  position is open. (`stop_keep` keeps them, on purpose.)
- An email "broken" or "high exposure": `status`, sent to Claude 📤; "broken / not flat after the stop": close the
  positions it names in Kraken's app.

---

## Part 4. From the phone (Termius, as `ops`)
| I want to | Type | You should see |
|---|---|---|
| See everything | `status` | the screen of Part 3 |
| Restart the bot | `sudo systemctl restart trading-bot` | back in a prompt; `status` in 20 minutes: a new session |
| Stop the bot (clean) | `sudo systemctl stop trading-bot` | `status`: `inactive`; every position closed |
| Stop it **keeping the positions** (a planned change only, Part 5) | `sudo stop_keep` | `Stopped, positions kept` |
| Start it | `sudo systemctl start trading-bot` | `status`: `active`, warm-up |
| Reboot the host | `sudo reboot` | the bot is back by itself within 3 minutes (then its 17-minute warm-up) |
| If the phone cannot log in | netcup panel in the browser → your server → **Screen / Console**; or **Restart / Stop** buttons there | |

**At stage 6** (real money), from Kraken's own app: close the open positions and **delete the API key** (it stops working at once).
That is the emergency stop that does not need the host at all.

---

## Part 5. Later: updating, a new run

### Updating the bot's code (`03_operations.md`, case 8) [host]
Only when Claude tells you the new code is merged into `master`. The run stops cleanly, the same run starts again (from flat):
```
sudo systemctl stop trading-bot
```
```
sudo git -C /opt/trading-bot pull
```
```
sudo bash /opt/trading-bot/deploy/trading_bot/install.sh
```
```
sudo systemctl start trading-bot
```
You should see: `git pull` lists the changed files; `install.sh` ends with `Installed.`; after 20 minutes `status` shows a new session
with the new commit. (The Python packages are the pinned ones: they change only when the pinned list changes in git.)

### A new run: another size, stop, or portfolio (cases 6 and 7)
A run never changes its own file: a change is **a new run**. Claude prepares the new portfolio folder in git; then:
```
sudo systemctl stop trading-bot
```
```
sudo git -C /opt/trading-bot pull
```
```
sudo nano /etc/trading-bot/run.env
```
Change `RUN_NAME=` to a **new name** and `PORTFOLIO=` to the new folder's `portfolio.json`; save and quit.
```
sudo systemctl start trading-bot
```
You should see: `status` shows the new run's name and, after the warm-up, its cycles. The old run's folder stays as it was.
(Starting the **same** run name with a different file is refused by the bot, on purpose.)

### Stop and keep the positions: a planned change without paying the fees again (`06_live.md`, cases 1 to 3)
For a change you plan: the max drawdown factor (`size`), a strategy or a coin switched off or on, a new version of the
code. Any other stop (`systemctl stop`, a reboot, a crash, the safety stop) closes everything, as before.
```
sudo stop_keep
```
You should see: `Stopped, positions kept (summary.md)`. Then the change:
- **New code only:** `sudo git -C /opt/trading-bot pull`, then `sudo bash /opt/trading-bot/deploy/trading_bot/install.sh`
  (the same run starts again).
- **Another portfolio** (another size, strategies or coins: Claude prepares its folder in git): `sudo git -C /opt/trading-bot pull`,
  then `sudo nano /etc/trading-bot/run.env`: a **new** `RUN_NAME=` and the new `PORTFOLIO=`.

Then:
```
sudo systemctl start trading-bot
```
You should see: `status` warming up (20 to 37 minutes), then at its first hourly cycle the orders in `summary.md`: only the
difference between the new targets and the positions held; a coin no longer in the portfolio is closed. Until that first
cycle the positions are held without being managed and the safety stop is not checked: start again soon after the stop.
A new run's safety stop starts from the account's total at its start.

### The switch to live (`06_live.md`, L3; on the live day only, with Claude)
Real orders need two lines in `/etc/trading-bot/run.env`: `MODE=live` **and** `ORDERS=--orders on`. Without the second
line the bot refuses to start in live; in paper it never sends an order, whatever that line says. Check what the
running bot was given (it prints its command line, no secret):
```
ps -o args= -C python | grep run_portfolio
```
You should see: in paper, a line ending with `--mode paper`; in live, ending with `--mode live --orders on`.

### When the service gave up (three failures in an hour)
`status` shows `failed`, and the alert email follows. Send `status` and
```
journalctl -u trading-bot -n 40 --no-pager
```
to Claude 📤. After the cause is fixed: `sudo systemctl reset-failed trading-bot && sudo systemctl start trading-bot`.

### If the Kraken key leaks, or at the end
Delete it on Kraken's Futures website (it stops at once). A new key: Part 1.7, then `sudo systemctl restart trading-bot`.
