# RESTORE.md — Setup Instructions for New Machine

Follow these steps exactly to restore the working environment on a new laptop.

---

## 1. Prerequisites

- Windows 11 (PowerShell 5.1+)
- Git installed and in PATH
- Python 3.11+ installed
- Node.js 20+ installed (for some tools)
- yt-dlp and ffmpeg installed and in PATH

---

## 2. Clone the Repository

```powershell
git clone https://github.com/VishweshPawar/Claude-code-migration.git
cd Claude-code-migration
```

---

## 3. Critical Startup Rule — **READ THIS FIRST**

### ⚠️ Free LLM API App Must Be Running Before Typing `cc`

The `cc` command (Claude Code with Headroom) requires the **Free LLM API** application to be running *before* you type `cc`.

1. Start **Free LLM API** from the Start Menu or its shortcut
2. Wait for it to show "Server running on http://127.0.0.1:8787"
3. **Then** open PowerShell and type `cc`

> If you type `cc` before the app is running, it will fail or hang.

---

## 4. Headroom Behavior

- **Headroom keeps running until the PC restarts**
- The **first `cc` after a restart is slow** (15–30 seconds) because Headroom cold-starts
- Subsequent `cc` calls are fast while the PC stays on

---

## 5. If Claude Code Freezes or Errors Under `cc`

**Do not force-kill or retry `cc`**. Instead:

1. Close the frozen `cc` window (Ctrl+C or close the tab)
2. Open a fresh PowerShell window
3. Type `claude` (plain command, not `cc`)
4. Continue working — plain `claude` bypasses Headroom

---

## 6. Health Check Routine

After typing `cc` and sending your first message, verify Headroom is healthy:

1. In the `cc` window: send any message (e.g., "hello")
2. Open a **second PowerShell window**
3. Run:

```powershell
Invoke-RestMethod http://127.0.0.1:8787/stats
```

4. You should see JSON output with stats. If you get an error or timeout, Headroom isn't ready — wait a few seconds and retry.

---

## 7. Restore Config Folders

These folders must exist in the repo root (they are tracked in git):

- `claude-config/` — Claude configuration backups
- `powershell-profile/` — PowerShell profile and modules

If either is missing, copy from your old machine or recreate:

```powershell
# Example: copy from old machine
# (run on old machine first to zip them)
# Then on new machine:
# unzip and place at repo root
```

---

## 8. Free LLM API App — Installation & Config

**The Free LLM API app is a 287 MB Electron desktop application. It is NOT tracked in this repo (too large).**

### Install on New Machine:
1. Download from the official source (check the project website or GitHub releases)
2. Install to default location: `%LOCALAPPDATA%\Programs\freellmapi-desktop\`
3. The app stores user config at: `%APPDATA%\FreeLLMAPI\config.json`

### Config (copy from `free-llm-api/config.json` in this repo):
```json
{
  "port": 31415,
  "launchDashboardShown": true,
  "theme": "dark"
}
```
4. Create `%APPDATA%\FreeLLMAPI\config.json` with the above content
5. The `apiKey` is set via environment variable `ANTHROPIC_AUTH_TOKEN` (see Secrets section)

### Verify it runs:
- Start from Start Menu
- Should show "Server running on http://127.0.0.1:8787" (stats endpoint)
- Gateway runs on port 31415 (set in config.json)

---

## 9. Headroom — Installation & Config

**Headroom v0.45.0** — Reverse proxy for Claude Code that routes through Free LLM API.

### Install on New Machine:
```powershell
# Option 1: Download binary (recommended)
mkdir -Force $env:USERPROFILE\.local\bin
curl -L https://github.com/davila7/headroom/releases/latest/download/headroom-windows-amd64.exe -o $env:USERPROFILE\.local\bin\headroom.exe

# Option 2: Build from source
# git clone https://github.com/davila7/headroom
# cd headroom && cargo build --release
# copy target\release\headroom.exe $env:USERPROFILE\.local\bin\headroom.exe
```

### Verify:
```powershell
headroom --version
# Should output: headroom, version 0.45.0
```

### Config:
- Headroom reads `ANTHROPIC_AUTH_TOKEN` and `ANTHROPIC_BASE_URL` from environment variables
- These are set by the `cc` function in the PowerShell profile (see step 13)

---

## 10. MCP Servers — Reinstallation

Two MCP servers are configured in `claude-config/mcp/mcpServers.json`:

### 1. `rea` (Reverse Engineering Agent)
- **Package**: `rea-agents` (npm)
- **Install**: `npm install -g rea-agents`
- **Config**: The path in `mcpServers.json` is machine-specific (points to npm cache). After reinstall, the path will be different.
- **Action**: After `npm install -g rea-agents`, run `which rea` or `where rea` to find the actual path, then update `claude-config/mcp/mcpServers.json` with the correct path to `rea.mjs`

### 2. `agentmemory` (Agent Memory Server)
- **Package**: `@agentmemory/mcp` (npm)
- **Install**: `npm install -g @agentmemory/mcp`
- **Config**: Uses `agentmemory` command directly (should be in PATH after global install)
- **Action**: No path update needed if installed globally

### To Restore Both:
```powershell
npm install -g rea-agents
npm install -g @agentmemory/mcp

# Find rea path (will be something like C:\Users\<name>\AppData\Roaming\npm\node_modules\rea-agents\scripts\rea.mjs)
where rea
# Or check: $env:APPDATA\npm\node_modules\rea-agents\scripts\rea.mjs

# Update mcpServers.json with the actual path
```

---

## 12. Secrets — DO NOT COMMIT

Create `SECRETS-DO-NOT-UPLOAD.txt` at the repo root (this file is in .gitignore).

Add these key **NAMES** (not values) that you must re-enter on the new laptop:

```
# Core
API_KEY                    # Free LLM API key
GATEWAY_URL                # Usually http://127.0.0.1:31415

# AI Providers (add as needed)
FAL_KEY
MINIMAX_API_KEY
REPLICATE_API_TOKEN
HIGGSFIELD_API_KEY
HIGGSFIELD_API_SECRET
KLING_API_KEY
GOOGLE_API_KEY
ELEVENLABS_API_KEY
OPENAI_API_KEY
XAI_API_KEY
DOUBAO_SPEECH_API_KEY
FISH_AUDIO_API_KEY
DASHSCOPE_API_KEY
TENCENT_TOKENHUB_API_KEY
SUNO_API_KEY
ARK_API_KEY
HEYGEN_API_KEY
LTX_API_KEY
PIKA_API_KEY
RUNWAY_API_KEY
VOLC_ACCESSKEY
VOLC_SECRETKEY
PEXELS_API_KEY
PIXABAY_API_KEY
UNSPLASH_ACCESS_KEY
HF_TOKEN
AZURE_SPEECH_KEY
AZURE_SPEECH_REGION
IDEOGRAM_API_KEY
CARTESIA_API_KEY
INWORLD_API_KEY
QWEN_IMAGE_21_PATH
BFL_API_KEY
BRIA_API_TOKEN
MISTRAL_API_KEY
MAI_ENDPOINT
MAI_API_KEY
MAI_IMAGE_DEPLOYMENT
MAI_IMAGE_MODEL
MAI_TRANSCRIBE_DEPLOYMENT
```

> **Never paste actual values into this repo.** Enter them in `.env` files locally only.

---

## 9. Install Python Dependencies

```powershell
cd claudepro
pip install -r requirements.txt
```

---

## 10. Verify Clip Folders Exist

```powershell
mkdir clips, output, clipping-project -Force
```

---

## 11. Test the Setup

1. Start Free LLM API app
2. Type `cc` in PowerShell
3. Send a test message
4. In second PowerShell: `Invoke-RestMethod http://127.0.0.1:8787/stats`
5. Run a test clip: `python app.py --help`

---

## 12. Key Paths to Remember

| Purpose | Path |
|---------|------|
| Repo root | `C:\ClaudeBackups\repo-staging` (or wherever you cloned) |
| Main work folder | `claudepro\` |
| Clips output | `claudepro\clips\` |
| Config backups | `claude-config\` |
| PowerShell profile | `powershell-profile\` |
| Secrets file (local only) | `SECRETS-DO-NOT-UPLOAD.txt` |
| Free LLM API port | `8787` (stats), `31415` (gateway) |

---

## 13. Troubleshooting

| Problem | Fix |
|---------|-----|
| `cc` hangs on startup | Free LLM API not running — start it first |
| `cc` works but slow every time | PC restarted — first run after restart is always slow |
| `cc` freezes mid-session | Close it, use plain `claude` instead |
| Stats endpoint returns error | Headroom not ready — wait and retry |
| yt-dlp/ffmpeg not found | Reinstall and ensure in PATH |
| Python import errors | Run `pip install -r requirements.txt` again |

---

**Last updated**: 2026-11-26