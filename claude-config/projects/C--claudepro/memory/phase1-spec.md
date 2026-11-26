# Phase 1 Spec: YouTube Clip Pipeline — Research Complete ✅

## Overview
Building a cloud-based YouTube clip pipeline that turns live streams/VODs into viral vertical Shorts (9:16, 1080x1920) with captions, hooks, and publishing packages — all without running heavy video/AI processing on the user's slow PC.

## Current State (Phase 1 — Research Complete ✅)

### What's Already Done
- **Research phase complete**: All cloud services identified and compared
- **Comparison table**: Services, free tiers, limits, stars, last updated (in NOTES.md)
- **Recommended $0 setup**: Groq Whisper (8 hrs/day free), Shotstack (10-credit trial), yt-dlp in cloud VM, FreeLLMAPI local gateway
- **Existing code base**: clip_viral.py with download/transcribe/find_hype/make_shorts pipeline already built under gta-clipper-skill
- **FreeLLMAPI local gateway**: Running at 127.0.0.1:31415 with config.json showing port 31415
- **Tools installed**: yt-dlp (winget), FFmpeg (winget), Python 3.15.2

### Research Findings (from NOTES.md)

| Service | Free Tier | Key Limits |
|---|---|---|
| **Groq Whisper** | 8 hrs audio/day | 20 RPM, 2000 req/day, 25 MB max file |
| **Deepgram** | $50 free credits | No credit card for free tier |
| **AssemblyAI** | $50 free credits | 13 open issues, no monthly limit mentioned |
| **Shotstack** | 10 credits (30 days) | $10/50 min after trial |
| **xenova/chat-downloader** | Open source | Python, MIT, no auth, JSON with timestamps |
| **YouTube Data API** | 10,000 units/day | Most calls cost 1 unit |
| **Claude Code / FreeLLMAPI** | User's local gateway | Used for AI judgment (titles, tags, trend analysis) |

### Recommended $0 Stack
1. **Download**: yt-dlp in cloud VM (GitHub Codespaces/Colab) with `--live-from-start --downloader aria2c`
2. **Transcription**: Groq Whisper API (8 hrs/day free, OpenAI-compatible)
3. **Video editing/cutting to 9:16**: Shotstack free tier (10-credit trial) OR cloud VM with ffmpeg
4. **AI judgment**: User's FreeLLMAPI local gateway (titles, descriptions, tags, trend analysis, virality scoring)
5. **User's PC role**: Text file I/O, downloading finished clips only

## What's Still Remaining (Phase 2 — to build after "go ahead")

### 2.1 Download Step (cloud yt-dlp with chunks for live streams)
- Download video/stream in best quality + audio
- For live streams: chunked download so user can get clips while live
- Final pass at end of stream
- Output: source.mp4 + info.json + chat.json (if available)

### 2.2 Transcribe Step (Groq Whisper API integration)
- Turn speech into text with timestamps
- Split long audio into pieces if Groq's 25 MB limit hit
- Output: transcript.json (word-level timestamps) + transcript.txt (compact)

### 2.3 Chat Analysis Step (10-second buckets)
- Download chat/replay chat with timestamps
- Every 10 seconds: measure message count, message speed, emote/spam spikes (LOL, W, 🔥, 😂, "clip it"), super chats, different chatters
- If no chat: use audio loudness/laughter spikes instead

### 2.4 Viral Moment Scoring (0-100)
- Combine transcript + chat spikes + audio energy
- Use FreeLLMAPI to judge each candidate
- Clips: 20-59 sec, strong hook first 2 sec, clean ending (never mid-sentence)
- Output: ranked list with VIRALITY SCORE + one-line reason

### 2.5 Cut and Format as Shorts (cloud rendering)
- Vertical 9:16, 1080x1920, high quality, loudness normalized
- Smart crop following speaker or main action
- Big, easy captions with key words highlighted
- Download finished clips to C:\claudepro\output\<video-name>\clip_01.mp4

### 2.6 Publishing Package (FreeLLMAPI)
For each clip:
- 3 title options (<60 chars, curiosity-driven)
- Description with hashtags (including #Shorts)
- 10-15 tags
- Thumbnail (best frame + short bold text, made in cloud or light tool)
- One-line "why this should work"
- Save as clip_01_info.txt + summary table for batch

## The Single Command
`make-clips "<link>" 5` — should produce 5 finished Shorts with publishing packages.

## Cost Estimate (aiming for $0)
- Groq Whisper: 8 hrs/day free → sufficient for testing
- Shotstack: 10-credit trial → enough for initial clips
- Cloud VM (GitHub Codespaces/Colab): free tier, ephemeral
- FreeLLMAPI: already running on user's machine → $0
- **Total**: $0 for Phase 1-2 setup

## Dependencies & Environment
- **yinstal​led**: yt-dlp, FFmpeg, Python 3.15.2
- **cloud VM**: GitHub Codespaces (free for public repos) or Colab Pro (not needed if using free tiers)
- **FreeLLMAPI**: Must be running at 127.0.0.1:31415 before starting
- **Existing code**: gta-clipper-skill scripts (download.py, transcribe.py, find_hype.py, make_shorts.py) — can reuse/adapt

## Verification Plan (before building)
1. Test yt-dlp download of a short YouTube video in cloud VM → source.mp4
2. Test Groq Whisper API on a 1-minute audio clip → transcript with timestamps
3. Test FreeLLMAPI with a simple prompt → valid response
4. Test Shotstack API or cloud ffmpeg → vertical 9:16 output

## Next Step
Wait for user's "go ahead" signal before building Phase 2 pipeline.