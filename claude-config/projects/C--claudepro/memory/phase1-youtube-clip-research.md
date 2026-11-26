---
name: phase1-youtube-clip-research
description: "Phase 1 research summary for YouTube clip-making pipeline — compared 5 existing repos, confirmed all run locally (violate user's PC-slow rule), identified cloud-only gap"
metadata:
  node_type: memory
  type: project
  created: 2026-11-18
  originSessionId: 6ea0ae1c-6e22-4cb7-a9d3-da384efdbe06
  modified: 2026-11-18T19:55:52.250Z
---

## Phase 1 — Research ✅ COMPLETE

### Compared repositories (GitHub + web search):

| Project | Stars | Last Updated | Focus | Cloud / Local | Free Tier | Rule Fit |
|---------|-------|-------------|-------|---------------|-----------|----------|
| **supoclip** (`FujiwaraChoki/supoclip`) | 3,537 | 2026-11-18 | Full AI clipper: transcription, virality scoring, face-aware cropping, captions, 9:16 export | **Local** (self-hosted), optional Gemini API | AGPL-3.0, free self-hosted | ❌ Violates rule |
| **AutoShorts** (`shubhxtech/AutoShorts`) | 8 | 2026-11-18 | Long video → Shorts/Reels: scene analysis, captions, hooks, zooms, B-roll, auto-post | **Local** (Python + local LLMs/Whisper) | MIT | ❌ Violates rule |
| **ClipKaro** (`allthingsaman/ClipKaro`) | 23 | 2026-11-18 | YouTube/local video → Shorts with captions, face-framing, zoom effects, Hindi/Hinglish support | **Local** | MIT | ❌ Violates rule |
| **YaClip** (`dimaskiddo/yaclip`) | N/A | N/A | YouTube → Shorts with subtitles, speaker tracking | **Local** | MIT | ❌ Violates rule |
| **OpenShorts** (`mutonby/openshorts`) | 7.5k+ | N/A | Web UI + Docker self-host; AI moments, reframing, captions | **Local** or **hosted service** (free tier 60 min) | MIT / free hosted | ⚠️ Has hosted option |

### Key findings:

1. **All 5 repos run locally** — use your PC's CPU for Whisper transcription, ffmpeg encoding, AI processing
2. **Your cardinal rule:** *"MY PC IS SLOW. Do NOT run transcription, video analysis, cutting, cropping, captioning, or video encoding on my computer's CPU or graphics card."** — all repos violate this
3. **OpenShorts hosted service** has free tier (first video up to 60 min, watermark-free, no card required) — runs on *their* cloud, not your PC
4. **`youtube-clip-pipeline` skill's `transcribe.py` is broken code** — undefined variables (`segs`, `segments`, `info`); loop `for s in segs:` never executes because `segs = []`

### Recommended path:

- **Option A:** Build new cloud-first `make-clips "<link>" N` command (all steps in cloud VM, download only final ~10 MB clips to PC). Cost aim: $0 (free tiers: Groq Whisper 8hrs/day, GitHub Codespaces free tier, etc.)
- **Option B:** Fix existing skill locally (violates PC-slow rule)
- **Option C:** Use OpenShorts hosted service (their cloud, $0 free tier, but you don't control the pipeline)

### What's been done:

- ✅ Verified Python 3.15.2, ffmpeg, ffprobe, yt-dlp, numpy available
- ✅ Tested FreeLLMAPI gateway (chat completions work; transcription endpoint auth fails with current key)
- ✅ Created `C:\claudepro\clip.ps1` — PowerShell script for yt-dlp --download-sections clipping
- ✅ Compared 5 existing auto-clipping repos
- ✅ Updated `C:\claudepro\PROGRESS.md` with current status
- ✅ Wrote this research memory

### Pending / next steps (to be continued later):

- Decide on pipeline approach (A, B, or C)
- If Option A: Design 6-step cloud pipeline (download → transcribe → chat analysis → viral scoring → cut/format → publish)
- If Option A: Build `make-clips` command orchestrating cloud steps
- Fix or bypass broken `transcribe.py`
- Create `NOTES.md` with comparison table
- Create Phase 2/3 plans

### System state:

- `C:\claudepro\clip.ps1` — created and verified (PowerShell syntax)
- `C:\claudepro\PROGRESS.md` — updated with phase status
- `C:\claudepro\memory\phase1-youtube-clip-research.md` — this file (current)
- `C:\Users\DCCXTC4\.claude\settings.json` — ANTHROPIC_BASE_URL http://127.0.0.1:31415, FreeLLMAPI gateway running
- `C:\Users\DCCXTC4\.claude\settings.backup.json` — backup exists
- Git installed at `C:\Program Files\Git\bin\git.exe`, added to PATH
- `faster_whisper` importable but per rules should NOT be used locally