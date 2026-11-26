---
name: klap-clone-unfinished
description: "Klap.app clone project - YouTube to viral shorts pipeline, paused at transcription phase"
metadata:
  node_type: memory
  type: project
  originSessionId: 02e513fc-fb0f-4805-83a0-fa84a2fb8479
  modified: 2026-11-18T20:09:03.071Z
---

# Klap Clone - UNFINISHED PROJECT

**Status:** Paused at transcription phase (Phase 3 of 7)

**Source URL:** https://youtu.be/Ywtya3SHMvU (GTA 6 gameplay reaction stream, ~32 min, Hindi/Hinglish)

## What's Done
1. ✅ **Download** - source.mp4 downloaded (136MB, 1080p)
2. ✅ **Audio extraction** - audio.wav extracted (62MB, 16kHz)
3. ✅ **Audio splitting** - 7 chunks of ~5 min each (audio_part000-006.wav)
4. ✅ **Re-encoding** - All chunks converted to 8000Hz mono for tiny model compatibility
5. ✅ **First chunk transcribed** - audio_part000.json complete (5 min, 149 segments, detected language: Hindi)

## What's Remaining
1. ⏳ **Transcribe chunks 1-6** - Run Whisper tiny model on audio_part001-006_low.wav
2. ⏳ **Concatenate transcripts** - Merge all 7 JSON files into single transcript.json with word-level timestamps
3. ⏳ **Find viral moments** - Run find_viral.py to produce hype.json
4. ⏳ **Select clips** - Run select_clips.py to produce clips.json
5. ⏳ **Render shorts** - Run make_shorts.py (9:16, 1080x1920, captions, hook text)
6. ⏳ **Deliver** - Copy shorts to C:\claudepro\clips\ + posting kit

## Key Technical Issue
**Whisper CPU memory allocation failures:**
- base model (139M): fails with 106MB allocation error
- tiny model: fails on 5-min chunks at 16kHz (2-3MB allocations)
- **Workaround**: Re-encode to 8000Hz mono before transcription

## Work Directory
`C:\claudepro\klap-clone\work\Ywtya3SHMvU\`

## Files Ready
- source.mp4
- audio_part000.json (transcribed)
- audio_part001_low.wav through audio_part006_low.wav (ready for transcription)

## Next Command to Run
```bash
for f in audio_part00{1..6}_low.wav; do
  /c/Python315/python.exe -m whisper "$f" --model tiny --language hi --output_format json --output_dir .
done
```

Then merge JSONs and continue pipeline.