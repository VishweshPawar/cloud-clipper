# EXCLUDED-ITEMS.md — Complete Exclusion Inventory

Generated on 2026-11-26. Every folder/file left out of the git repo, with sizes and recovery instructions.

---

## Large Folders Excluded Entirely

| Folder | Size | Reason | Recovery |
|--------|------|--------|----------|
| `ghidra/` | 880 MB | Ghidra reverse engineering suite (20k+ files, 2 zips 50-100MB each) | Re-download from https://ghidra-sre.org/ |
| `neonclipping/` | 1.0 GB | Local video clipping app with bundled ffmpeg (321 MB ffmpeg binaries alone) | Re-clone from source or re-download release; ffmpeg binaries at https://ffmpeg.org/download.html |
| `neonclipping/ffmpeg/bin/` | 321 MB | ffmpeg.exe (168 MB) + ffprobe.exe (168 MB) | Download from https://www.gyan.dev/ffmpeg/builds/ |
| `openmontage/` | 473 MB | AI video editing toolkit (node_modules, models, assets) | Re-clone from source; run `npm install` in subfolders; some models must be re-downloaded |
| `klap-clone/` | 115 MB | Short-form video generator (work dir, models) | Re-clone; `klap-clone/work/` is runtime-only |
| `twinejs/` | 14 MB | Interactive fiction tool | Re-clone from https://github.com/klembot/twinejs |
| `research/claude-seo/` | 14 MB | SEO research project | Re-clone from source |
| `clips/` | 0 B | Output clips (empty currently) | Recreated automatically when making clips |
| `output/` | 379 KB | Processing output (empty currently) | Recreated automatically |

---

## Per-Project Inclusion/Exclusion Details

### neonclipping (`claudepro/neonclipping/`)
**TRACKED in repo (210 files):**
- All source code: `src/`, `components/`, `pages/`, `lib/`, `hooks/`, `utils/`
- Config files: `package.json`, `tsconfig.json`, `next.config.js`, `tailwind.config.js`
- Documentation: `README.md`, `CLAUDE.md`, `PROGRESS.md`
- Scripts: `scripts/`
- Tests: `__tests__/`, `*.test.ts`, `*.test.tsx`
- **`.gitkeep` files** to preserve empty directory structure:
  - `data/transcripts/.gitkeep`
  - `data/recordings/.gitkeep` (recordings themselves excluded)

**EXCLUDED from repo (via .gitignore):**
- `ffmpeg/bin/ffmpeg.exe` (168 MB)
- `ffmpeg/bin/ffprobe.exe` (168 MB)
- `data/**/recording.ts` (actual recording files)
- `node_modules/` (regenerated via `npm install`)
- `.next/` (build output)
- `*.log` files
- `.env*` files (secrets)

### openmontage (`claudepro/openmontage/`)
**TRACKED in repo (2,271 files):**
- All source code across subpackages: `packages/*/src/`, `apps/*/src/`
- Config files: `package.json`, `tsconfig.json`, `turbo.json`, `pnpm-workspace.yaml`
- Documentation: `README.md`, `docs/`, `CLAUDE.md` (if present)
- Tests: `**/*.test.ts`, `**/*.spec.ts`
- Scripts and tooling

**EXCLUDED from repo (via .gitignore and size):**
- `node_modules/` in all subpackages (regenerated via `pnpm install` or `npm install`)
- `.next/`, `dist/`, `build/` (build outputs)
- `*.log` files
- `.env*` files (secrets — see `.env.example` for template)
- Model weights and large assets (re-download from sources)
- IDE folders: `.vscode/`, `.idea/`

### klap-clone (`claudepro/klap-clone/`)
**TRACKED in repo (10 files):**
- Main scripts: `clip.py`, `viral.py`, `klap.py`, `app.py`
- Config: `CLAUDE.md`, `PROGRESS.md`, `requirements.txt`, `config.yaml`
- **`clips/.gitkeep`** — preserves clips directory structure

**EXCLUDED from repo (via .gitignore):**
- `work/` — entire runtime working directory (115 MB) with temp files, models, cached data
- `clips/*.mp4` — actual video clips (excluded by `*.mp4` pattern)
- `node_modules/` (if any)
- `__pycache__/`, `*.pyc`
- `.env*` files (secrets)
- Any downloaded model files

---

## Files Excluded by Pattern (.gitignore)

| Pattern | Examples | Reason | Recovery |
|---------|----------|--------|----------|
| `*.mp4`, `*.wav`, `*.mkv`, `*.webm`, `*.flv`, `*.avi`, `*.mov`, `*.wmv` | Any video/audio | Too large for git | Re-download source videos via yt-dlp |
| `node_modules/` | All nested node_modules | Regeneratable | Run `npm install` in each project |
| `__pycache__/`, `*.pyc`, `*.pyo` | Python bytecode | Regeneratable | Run Python scripts again |
| `*.log` | Log files | Ephemeral | Regenerated on run |
| `*.env`, `.env*`, `env/` | Environment files | Contain secrets | Copy from `SECRETS-DO-NOT-UPLOAD.txt` references |
| `history.jsonl` | `.claude/history.jsonl` (130 KB) | Session history, contains PII | Lost — cannot be recreated |
| `sessions/` | `.claude/sessions/` | Session transcripts | Lost — cannot be recreated |
| `*.backup*`, `*.bak` | Backup files | Redundant | Lost — recreate from originals |
| `*.tar`, `*.zip` | Archives | Too large | Re-download from source |
| `.vscode/`, `.idea/`, `*.swp`, `*.swo` | Editor files | Personal config | Recreate from editor |
| `.DS_Store`, `Thumbs.db` | OS files | Auto-generated | Ignore |

---

## Specific Large Files (>50 MB) in Tracked Folders

| File | Size | Location | Status |
|------|------|----------|--------|
| `GhidraAPI_javadoc.zip` | ~100 MB | `ghidra/ghidra_12.2/ghidra_12.2_PUBLIC/docs/` | Excluded (in ghidra/) |
| `ghidra_12.2_PUBLIC_20261016_Jython.zip` | ~80 MB | `ghidra/ghidra_12.2/ghidra_12.2_PUBLIC/Extensions/Ghidra/` | Excluded (in ghidra/) |
| `ffmpeg.exe` | 168 MB | `neonclipping/ffmpeg/bin/` | Excluded (in neonclipping/) |
| `ffprobe.exe` | 168 MB | `neonclipping/ffmpeg/bin/` | Excluded (in neonclipping/) |

---

## What Is Simply Lost (Cannot Be Recovered)

1. **`.claude/history.jsonl`** (130 KB) — Full session history with all conversations, tool calls, and outputs. Contains PII and secrets. Not backed up.
2. **`.claude/sessions/`** — Individual session transcript files. Not backed up.
3. **`.claude/cache/`** — Plugin and command cache. Regenerates on use.
4. **`.claude/daemon.log`**, `.claude/daemon.status.json`, `.claude/daemon.lock` — Daemon runtime state. Regenerates.
5. **`.claude/jobs/`**, `.claude/tasks/` — Background job queue. Lost.
6. **`.claude/file-history/`**, `.claude/shell-snapshots/` — Internal state. Lost.
7. **`.claude/state/`** — CLI state. Regenerates.
8. **`.claude/backups/`** — Settings backups. Only latest settings.json/local.json saved in repo.
9. **`.claude/plugin-cache/`**, `.plugins.cache/` — Plugin downloads. Re-downloaded on reinstall.

---

## Recovery Summary

| Category | Can Recover? | How |
|----------|--------------|-----|
| Ghidra | Yes | Download from ghidra-sre.org |
| Neon Clipping + ffmpeg | Yes | Re-clone + download ffmpeg from gyan.dev |
| OpenMontage | Yes | Re-clone + `npm install` |
| Klap Clone | Yes | Re-clone |
| TwineJS | Yes | Re-clone from GitHub |
| claude-seo | Yes | Re-clone from source |
| Python/Node global tools | Yes | `pip install`, `npm install -g`, winget |
| PowerShell profile | Yes | Copy from `powershell-profile/` in repo |
| Claude config | Yes | Copy from `claude-config/` in repo |
| Plugins | Yes | `claude plugin install <name>@<marketplace>` |
| Session history | **NO** | Lost forever |
| Session transcripts | **NO** | Lost forever |
| Daemon logs/state | **NO** | Regenerates on use |
| Cache directories | **NO** | Regenerates on use |

---

## To Restore on New Machine

1. Clone this repo
2. Copy `claude-config/` → `%USERPROFILE%\.claude\` (merge, don't overwrite everything)
3. Copy `powershell-profile/*.ps1` → `$PROFILE` and `$PROFILE.CurrentUserAllHosts`
4. Run `SECRETS-DO-NOT-UPLOAD.txt` referenced installs
5. Reinstall global tools (Python, Node, ffmpeg, yt-dlp, Git, Headroom, Claude Code)
6. Reinstall plugins: run each `claude plugin install` command from PLUGINS.md
7. Re-download large folders (ghidra, neonclipping, openmontage, klap-clone) if needed