---
name: reel-short-downloader-unfinished
description: Unfinished project — Reel & Short Downloader skill (download Instagram Reels + YouTube Shorts with SEO metadata)
metadata:
  node_type: memory
  type: project
  originSessionId: 1b2a57c6-8420-4959-9fc9-88ebb9d27b28
  modified: 2026-11-18T19:54:20.947Z
---

# Reel & Short Downloader Skill — Unfinished

**Status:** Paused — waiting for user to provide first test link + quantity/date range

## What's done
- Created skill at `C:\claudepro\.claude\skills\reel-short-downloader\` with:
  - `CLAUDE.md` — skill activation trigger
  - `SKILL.md` — full pipeline documentation with Gotcha sections
- Created output directories:
  - `C:\claudepro\yt\downloaded\insta` (Instagram Reels)
  - `C:\claudepro\yt\downloaded\yt` (YouTube Shorts/videos)
- Updated `PROGRESS.md` with Phase 2 status

## What's left (to resume)
1. User provides Instagram/YouTube link + quantity (e.g., "last 10 reels") or date range
2. Build the download script that:
   - Lists available videos from the account
   - Filters by user's quantity/date criteria
   - Downloads highest quality video
   - Saves description.txt (with SEO tweaks for YT Shorts)
   - Saves tags.txt (converted for platform)
   - Saves thumbnail.jpg (highest res)
3. Test with first real link
4. Fix any platform-specific issues

## How to resume
Say: "Continue the Reel & Short Downloader" or "Download my reels from [link], last 10"

**Related:** [[reel-short-downloader-skill]], [[clip-maker-progress]], [[phase1-youtube-clip-research]]