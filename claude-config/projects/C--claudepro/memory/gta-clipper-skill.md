---
name: gta-clipper-skill
description: GTA Clipper Skill — turn stream/VOD links into viral shorts. Located at X:\Ai\gta-clipper-skill\gta clipper skill
metadata:
  node_type: memory
  type: reference
  originSessionId: 6045b6bf-9424-4e69-b2bf-832061424597
  modified: 2026-11-17T22:50:44.246Z
---

The user has a **GTA Clipper Skill** at `X:\Ai\gta-clipper-skill\gta clipper skill`. It turns any stream/VOD link (YouTube live/VOD, Twitch, Kick, etc.) into ready-to-post viral vertical shorts.

**Trigger:** User pastes a stream/video link or asks for shorts/reels/clips (e.g., "is stream se viral shorts banao <link>").

**5 Steps (from SKILL.md):**
1. **Setup check** — `python3 scripts/check_setup.py` (first run only). Installs anything missing.
2. **Download** — `python3 scripts/download.py "<URL>" --out work/<id>` → `source.mp4`, `info.json`, optional `chat.json`. Supports `--section`, `--cookies-from-browser`.
3. **Transcribe** — `python3 scripts/transcribe.py work/<id>/source.mp4 --model small` → `transcript.json` (word-level timestamps) + `transcript.txt`. Use `--model medium` for Hindi/Hinglish; `--language hi` to force Hindi.
4. **Find hype moments** — `python3 scripts/find_hype.py work/<id>` → `hype.json` (top windows by audio + speech + chat signals). User then picks clips using `references/viral-rules.md`, writes `clips.json` (id, start, end, hook, title, reason, score).
5. **Render shorts** — `python3 scripts/make_shorts.py work/<id> --layout blur` → `work/<id>/shorts/short_01.mp4…` with captions, hook text, loudness-normalized audio. Layouts: `blur` (default), `crop`, `facecam`. Flags: `--only`, `--no-captions`, `--caption-color`, `--font`, `--preview`, `--snapshot`.

**Viral rules (references/viral-rules.md):** Big emotional reaction, clutch play, fail/karma, funny interaction, story with payoff, hot take. Hooks must start at the peak, never with greetings. 20–59s. End on punchline. Skip moments needing context, silences, copyrighted music, personal info. Title = hook + emoji + game tag (<70 chars). 5–8 hashtags.

**Requirements:** yt-dlp, faster-whisper, numpy, ffmpeg.

**Editing Process (from video 2:54–4:09):** The AI handles four things automatically:
- **Zooming:** Face-tracking for both streamers and in-game characters.
- **Captions:** Transcribes audio (including Hindi) and adds highlighted captions.
- **Post-Processing:** Adds music, sound effects, and provides a table ranking each clip's viral potential.
- **Customization:** Users interact with Claude like a human editor to change colors, timing, or animations.

**Important notes:**
- Only clip streams the user owns or has permission to repost.
- Everything runs locally; nothing is uploaded.
- Long streams: transcription is the slow part (~5–15 min/hour on CPU).

**User preferences to apply:** Address the user as [[user-nickname-boss]]. Keep progress updates short and in the language the user uses (Hinglish is fine).