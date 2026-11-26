---
name: clip_maker_progress
description: "Progress on Clip Maker app - pipeline tested up to download step, transcribe step needs testing"
metadata:
  node_type: memory
  type: project
  originSessionId: 8c032642-0204-4a11-bf8b-61a58a62f982
  modified: 2026-11-18T19:28:21.363Z
---

# Clip Maker Progress (2026-11-19)

## What's Done
- **Clip Maker app** (`C:\claudepro\Clip Maker.bat` + `app.py`) is built and runs at `http://127.0.0.1:5000`
- **UI** has: YouTube link input, clip count, FreeLLMAPI settings (API key + gateway URL), Test Connection button, Make Clips button with progress bar
- **Config** saved in `C:\claudepro\.env` (API_KEY + GATEWAY_URL)
- **Download step** works — tested with "Me at the zoo" (19s video), downloaded `source.mp4` to `output/video_test2/`
- **FreeLLMAPI gateway** confirmed running at `http://127.0.0.1:31415` with 331 models available
- **Test Connection** button returns "Gateway connection OK"

## Where We Stopped
- **Transcribe step** needs testing — the `transcribe.py` script is rewritten for cloud-only Groq Whisper via FreeLLMAPI (splits audio into ≤24MB chunks)
- Need to run: `python .claude/skills/youtube-clip-pipeline/scripts/transcribe.py output/video_test2/source.mp4 --model small --language auto`
- Then: `find_hype.py` → auto-pick clips → `make_shorts.py` → posting-kit.md

## Files to Check Next
- `C:\claudepro\output\video_test2\source.mp4` (downloaded, 533KB, 19s)
- `C:\claudepro\.claude\skills\youtube-clip-pipeline\scripts\transcribe.py` (cloud-only, uses FreeLLMAPI gateway)
- Pipeline runs in background thread from Flask `/make-clips` endpoint

## Free Limits to Watch
- Groq Whisper: 8 hours/day free, 25 MB/file limit (script splits into 24MB chunks)
- FreeLLMAPI gateway must be running locally

## Next Steps When Resuming
1. Test transcribe step on the 19s video (should be fast)
2. Run find_hype, make_shorts, verify shorts generated in `output/video_test2/shorts/`
3. Add "Open Folder" button to UI
4. Create NOTES.md and PROGRESS.md in C:\claudepro
5. Test with a slightly longer video (5-10 min)