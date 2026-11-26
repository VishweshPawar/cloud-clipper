---
name: youtube-clip-pipeline-skill
description: YouTube Clip Pipeline skill created 2026-11-18 with gotcha sections for each pipeline step to prevent repeated mistakes
metadata:
  node_type: memory
  type: project
  originSessionId: 8e887486-2659-4083-832e-1efc48e1fb67
  modified: 2026-11-18T17:08:47.229Z
---

Created on 2026-11-18 at `.claude/skills/youtube-clip-pipeline/`. This is the cloud-based YouTube clip pipeline skill that turns live streams/VODs into viral vertical Shorts.

Key design: the SKILL.md includes a "Gotcha Sections" block at the top that highlights the most common mistake for each of the 6 pipeline steps (download, transcribe, chat analysis, viral scoring, render shorts, publishing). This was added per BOSS's request to "enhance any skill I use to include a gotcha section, so we don't make same mistakes again."

The gotchas cover:
1. Download — use `--section` for long streams, don't download the whole thing
2. Transcribe — use `--model medium --language hi` for Hindi/Hinglish content
3. Chat analysis — `--no-chat` for non-YouTube platforms (Twitch/Kick have no chat.json)
4. Viral scoring — only score clips understandable with zero context
5. Render shorts — use `--layout crop` for centered action, not default blur
6. Publishing — keep titles under 65 chars to avoid truncation

Scripts are copied from the existing gta-clipper skill (download.py, transcribe.py, find_hype.py, make_shorts.py) plus a new check_setup.py and requirements.txt.

Related: [[gta-clipper-skill]], [[clipping-workflow-reference]]