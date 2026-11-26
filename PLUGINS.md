# PLUGINS.md — Complete Plugin & Tool Inventory

Generated from `installed_plugins.json` and `known_marketplaces.json` on 2026-11-26.

---

## Claude Code Plugins (User Scope)

### 1. mattpocock-skills@claude-plugins-official
- **Version**: 1.3.1
- **Marketplace**: `claude-plugins-official` (github.com/anthropics/claude-plugins-official)
- **Install Path**: `%USERPROFILE%\.claude\plugins\cache\claude-plugins-official\mattpocock-skills\1.3.1`
- **Reinstall Command**:
  ```powershell
  claude plugin install mattpocock-skills@claude-plugins-official
  ```

### 2. agentmemory@agentmemory
- **Version**: 0.9.33
- **Marketplace**: `agentmemory` (github.com/rohitg00/agentmemory)
- **Install Path**: `%USERPROFILE%\.claude\plugins\cache\agentmemory\agentmemory\0.9.33`
- **Reinstall Command**:
  ```powershell
  claude plugin install agentmemory@agentmemory
  ```

### 3. watch@claude-video
- **Version**: 0.3.2
- **Marketplace**: `claude-video` (github.com/bradautomates/claude-video)
- **Install Path**: `%USERPROFILE%\.claude\plugins\cache\claude-video\watch\0.3.2`
- **Reinstall Command**:
  ```powershell
  claude plugin install watch@claude-video
  ```

### 4. compound-engineering@compound-engineering-plugin
- **Version**: 3.38.3
- **Marketplace**: `compound-engineering-plugin` (github.com/EveryInc/compound-engineering-plugin)
- **Install Path**: `%USERPROFILE%\.claude\plugins\cache\compound-engineering-plugin\compound-engineering\3.38.3`
- **Reinstall Command**:
  ```powershell
  claude plugin install compound-engineering@compound-engineering-plugin
  ```

### 5. everything-claude-code@everything-claude-code
- **Version**: 432485ba6b92
- **Marketplace**: `everything-claude-code` (github.com/worldflowai/everything-claude-code)
- **Install Path**: `%USERPROFILE%\.claude\plugins\cache\everything-claude-code\everything-claude-code\432485ba6b92`
- **Reinstall Command**:
  ```powershell
  claude plugin install everything-claude-code@everything-claude-code
  ```

---

## Marketplaces (auto-configured via settings.json)

| Marketplace | Source | Repo | Install Location |
|-------------|--------|------|------------------|
| claude-plugins-official | github | anthropics/claude-plugins-official | `%USERPROFILE%\.claude\plugins\marketplaces\claude-plugins-official` |
| agentmemory | github | rohitg00/agentmemory | `%USERPROFILE%\.claude\plugins\marketplaces\agentmemory` |
| claude-video | github | bradautomates/claude-video | `%USERPROFILE%\.claude\plugins\marketplaces\claude-video` |
| compound-engineering-plugin | github | EveryInc/compound-engineering-plugin | `%USERPROFILE%\.claude\plugins\marketplaces\compound-engineering-plugin` |
| everything-claude-code | github | worldflowai/everything-claude-code | `%USERPROFILE%\.claude\plugins\marketplaces\everything-claude-code` |

**To add all marketplaces at once**:
```powershell
# These are auto-added when you install any plugin from them
# Or manually add via: claude plugin marketplace add <name> <github-repo>
```

---

## Global Tools & Versions

### Python
- **Version**: 3.11+ (check with `python --version`)
- **Reinstall**: Download from python.org or `winget install Python.Python.3.11`
- **Key packages** (from pip list / requirements.txt):
  - `yt-dlp` — `pip install yt-dlp`
  - `openai` — `pip install openai`
  - `anthropic` — `pip install anthropic`
  - `requests` — `pip install requests`
  - `python-dotenv` — `pip install python-dotenv`

### Node.js
- **Version**: 20+ (check with `node --version`)
- **Reinstall**: `winget install OpenJS.NodeJS` or from nodejs.org
- **Global npm packages**:
  - `rea-agents` (for MCP) — `npm install -g rea-agents`
  - `agentmemory` (MCP server) — `npm install -g @agentmemory/mcp`

### ffmpeg
- **Version**: 6.0+ (check with `ffmpeg -version`)
- **Reinstall**: `winget install Gyan.FFmpeg` or download from ffmpeg.org
- **Required for**: yt-dlp video processing, clip generation

### yt-dlp
- **Version**: 2024+ (check with `yt-dlp --version`)
- **Reinstall**: `pip install -U yt-dlp` or `winget install yt-dlp`

### Git
- **Version**: 2.40+ (check with `git --version`)
- **Reinstall**: `winget install Git.Git`

### PowerShell
- **Version**: 5.1 (built into Windows 11) or 7.x (optional)
- **PS 7 install**: `winget install Microsoft.PowerShell`

### Headroom
- **Version**: 0.45.0 (check with `headroom --version`)
- **Source**: Built from source or downloaded binary
- **Location**: `%USERPROFILE%\.local\bin\headroom.exe` (fallback: `headroom` in PATH)
- **Reinstall**: `curl -L https://github.com/davila7/headroom/releases/latest/download/headroom-windows-amd64.exe -o %USERPROFILE%\.local\bin\headroom.exe` (or build from source at https://github.com/davila7/headroom)

### Claude Code
- **Version**: 2.1.318+ (check with `claude --version`)
- **Reinstall**: `npm install -g @anthropic-ai/claude-code` or official installer

---

## Project-Specific Tools (in C:\claudepro)

### Neon Clipping (`claudepro/neonclipping/`)
- Local video clipping app with bundled ffmpeg
- **ffmpeg location**: `claudepro/neonclipping/ffmpeg/bin/ffmpeg.exe`
- **Excluded from repo**: ffmpeg binaries, recordings

### OpenMontage (`claudepro/openmontage/`)
- AI video editing toolkit
- Requires: Node.js, Python, various API keys (see .env.example)

### Klap Clone (`claudepro/klap-clone/`)
- Short-form video generator
- Work directory excluded: `klap-clone/work/`

### GTA Clipper (`claudepro/gta-clipper/`)
- GTA gameplay clipper