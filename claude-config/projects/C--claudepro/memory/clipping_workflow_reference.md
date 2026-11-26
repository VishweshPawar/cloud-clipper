---
name: clipping-workflow-reference
description: Fantum AI YouTube Shorts clipping workflow instructions and rules
metadata:
  node_type: memory
  type: project
  originSessionId: 6045b6bf-9424-4e69-b2bf-832061424597
  modified: 2026-11-17T22:50:36.851Z
---

The user ([[user-nickname-boss]]) provided a complete YouTube Shorts clipping workflow reference ("Fantum AI Claude Code Clipping Prompt Pack").

**Key Rules & Steps:**
1. **Folder Layout:** `clipping-project/` containing `input/` (`podcast.mp4`) and `output/` (`clips/` + `clips_report.md`, `final/`).
2. **Instruction File (`CLIPPING_INSTRUCTIONS.md`):**
   - Tools: `ffmpeg`, `faster-whisper` (always ask before installing).
   - Transcription: word-level timestamps to `transcript.json`.
   - Moment Scoring (1-10): hook in first 3s, payoff, standalone sense, clean ending. Duration: 30–60s.
   - Output Spec: 1080x1920 vertical (9:16), 30 fps, H.264, AAC audio normalized to -14 LUFS, speaker's face centered.
   - Report: `output/clips_report.md` with start/end time, score, reason, hook title.
3. **Extraction & Editing:**
   - Test with 2 clips first.
   - Edit spec (Prompt 3B): Word-by-word captions (2-4 words, bold white sans-serif, active word yellow `#FFD400`, safe zones avoiding top 10%, bottom 15%, right 12%), hook title in top black rounded box for first 3s, punch-in zooms (1.00 to 1.08) on key lines every 4-6s, remove silences > 0.4s without cutting words, normalize audio to -14 LUFS.
4. **The Editing Process (video timestamp 2:54 - 4:09):** The AI automatically handles:
   - **Zooming:** Face-tracking for both streamers and in-game characters.
   - **Captions:** Transcribes the audio (including Hindi) and adds highlighted captions.
   - **Post-Processing:** Adds music, sound effects, and provides a table ranking each clip's viral potential.
   - **Customization:** Users can interact with Claude like a human editor to change colors, timing, or animations.
5. **User Prefs:** Address the user as [[user-nickname-boss]]. Note: ANSI/terminal color formatting isn't supported in standard markdown output, so highlight important terms/instructions and the name BOSS clearly using bolding or formatting.
