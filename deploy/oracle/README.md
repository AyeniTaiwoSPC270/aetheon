# Running the Aethon Telegram bot on Oracle Cloud (Always Free)

The bot (`src/telegram/bot.py`) is a long-polling process. Once it runs on a VM, `/book`, `/chapter <n>`, `/status` and `/query` work with your PC off.

## 1. Create the VM (Oracle console, you do this)
1. Sign in at cloud.oracle.com and pick your **home region** (it can't be changed later; Always Free A1 capacity varies by region).
2. **Compute → Instances → Create instance.**
   - Image: **Canonical Ubuntu 22.04 or 24.04** (aarch64).
   - Shape: **VM.Standard.A1.Flex**, **2 OCPU / 12 GB** (free allowance is up to 4 OCPU / 24 GB). Don't use the 1 GB AMD "Micro" shape: the bot imports `sentence-transformers`/`chromadb` (PyTorch) and will run out of memory.
   - Networking: keep the default public subnet and **assign a public IPv4**. The bot only makes *outbound* connections, so no inbound ports are needed beyond SSH (22).
   - SSH keys: **generate and download the private key** (or paste your own public key).
   - If you get "Out of capacity", try another availability domain or retry later.
3. Connect: `ssh -i <your-key>.key ubuntu@<public-ip>`

## 2. Put the secrets on the VM (never paste them into chat or commit them)
```bash
git clone https://github.com/AyeniTaiwoSPC270/aetheon.git ~/aetheon
cd ~/aetheon
nano .env        # add exactly these two lines, with your real values:
                 #   TELEGRAM_BOT_TOKEN=...
                 #   TELEGRAM_CHAT_ID=...
chmod 600 .env
```
(Alternatively `scp` your local `.env` up, but that copies your Gemini keys too, which the bot doesn't need. Prefer the two-line file.)

## 3. Install and start
```bash
bash deploy/oracle/setup.sh
```
It installs `uv`, installs dependencies (no dev group), builds the lore index for `/query`, and installs/starts a systemd service that restarts on crash and starts on boot. Check it:
```bash
sudo systemctl status aethon-bot
journalctl -u aethon-bot -f
```
Then send `/status` to the bot in Telegram.

## 4. Stop the Windows copy first
Two processes polling the same bot token fight each other (Telegram returns `409 Conflict`). Before starting the VM bot, **disable the Windows Task Scheduler entry** that runs `scripts/telegram-bot-task-scheduler-run.ps1` and end any running bot process.

## 5. Updating the book later
Push from your PC, then on the VM:
```bash
bash ~/aetheon/deploy/oracle/update.sh
```

## Notes
- The VM's copy of the repo is **read-mostly**. `/pause`, `/resume`, `/skip` and `/regen` edit files (e.g. `config.yaml`, the index) on the VM, which then differ from GitHub and can block `git pull --ff-only`. Use them only if you need to; otherwise do chapter work locally and push.
- The repo is currently **public**, so the clone needs no credentials. If you make it private, add a read-only **deploy key** on the VM (`ssh-keygen`, add the `.pub` under repo Settings → Deploy keys) and set `REPO_URL=git@github.com:AyeniTaiwoSPC270/aetheon.git`.
- Don't enable the nightly pipeline/InkOS on the VM; InkOS is paused and that needs Gemini quota.
