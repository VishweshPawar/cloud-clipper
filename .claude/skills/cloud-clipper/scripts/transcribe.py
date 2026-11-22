#!/usr/bin/env python3
"""Cloud-only transcription using Groq Whisper API directly.

- Splits audio into chunks < 24MB (Groq limit)
- Smart auto-detect: samples 3 parts, uses majority language for full video
- Hindi mode: sends Devanagari gaming words as prompt
- Transcribes via HTTP POST to Groq API
- Synthesizes word timestamps
- Writes transcript.json + transcript.txt

Usage: python3 transcribe.py source.mp4 --groq-key "<key>" [--model whisper-large-v3-turbo] [--language auto|hi|en]
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.request
import tempfile


HINDI_HINT = "भाई, अरे, क्या, भाग, मार, मर गया, चल, चलो, वाह, ओह, वॉव, लोल, हाहा, बाप रे, या अल्लाह, गॉड"


def groq_post(file_path, groq_key, model="whisper-large-v3-turbo", language="auto", prompt=None):
    url = "https://api.groq.com/openai/v1/audio/transcriptions"

    with open(file_path, "rb") as f:
        file_data = f.read()

    boundary = "----GroqBoundary7MA4YWxkTrZu0gW"
    parts = []

    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="model"\r\n\r\n{model}\r\n'.encode())
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="response_format"\r\n\r\nverbose_json\r\n'.encode())

    if language != "auto":
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="language"\r\n\r\n{language}\r\n'.encode())

    if prompt:
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="prompt"\r\n\r\n{prompt}\r\n'.encode())

    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="audio.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode())
    parts.append(file_data)
    parts.append(f'\r\n--{boundary}--\r\n'.encode())

    data = b''.join(parts)

    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {groq_key}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"Groq API error: {e}", file=sys.stderr)
        return {"segments": [], "text": "", "language": "en"}


def get_video_duration(video_path):
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
         "-of", "csv=p=0", video_path],
        capture_output=True, text=True,
    )
    return float(result.stdout.strip())


def extract_audio_sample(video_path, start_sec, duration_sec, output_path):
    """Extract a short audio sample for language detection."""
    subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-i", video_path,
            "-ss", str(start_sec),
            "-t", str(duration_sec),
            "-vn", "-ac", "1", "-ar", "16000",
            "-acodec", "libmp3lame", "-qscale:a", "2",
            output_path,
        ],
        capture_output=True, text=True,
    )
    return output_path


def detect_language(video_path, groq_key, model):
    """Detect language from 3 samples (10%, 50%, 90%), return majority."""
    dur = get_video_duration(video_path)
    sample_duration = min(30.0, dur / 10)  # max 30s per sample
    sample_points = [dur * 0.1, dur * 0.5, dur * 0.9]
    if dur < 30:
        sample_points = [dur * 0.5]

    languages = []
    for i, start in enumerate(sample_points):
        end = min(start + sample_duration, dur)
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
            sample_path = tmp.name
        try:
            extract_audio_sample(video_path, start, end - start, sample_path)
            resp = groq_post(sample_path, groq_key, model, "auto")
            lang = resp.get("language", "en")
            languages.append(lang)
            print(f"  Sample {i+1}: detected language = {lang}")
        except Exception as e:
            print(f"  Sample {i+1} failed: {e}")
            languages.append("en")
        finally:
            try:
                os.remove(sample_path)
            except Exception:
                pass

    if not languages:
        return "en"
    majority = max(set(languages), key=languages.count)
    print(f"  → Majority language: {majority} (from {languages})")
    return majority


def split_audio_chunks(video_path):
    dur = get_video_duration(video_path)
    chunk_duration = 25.0
    chunks = []
    pos = 0.0
    while pos < dur:
        end = min(pos + chunk_duration, dur)
        chunk_name = f"_chunk_{len(chunks):04d}.mp3"
        subprocess.run(
            [
                "ffmpeg", "-v", "error", "-y",
                "-i", video_path,
                "-ss", str(pos),
                "-to", str(end),
                "-vn", "-ac", "1", "-ar", "8000", "-acodec", "libmp3lame",
                "-qscale:a", "2",
                chunk_name,
            ],
            capture_output=True, text=True,
        )
        chunks.append((chunk_name, pos, end))
        pos += chunk_duration
    return chunks


def synthesize_words(segments, chunk_offset=0):
    words = []
    for seg in segments:
        txt = seg.get("text", "").strip()
        if not txt:
            continue
        s = seg.get("start", 0) + chunk_offset
        e = seg.get("end", 0) + chunk_offset
        ws = txt.split()
        if not ws:
            continue
        dur = (e - s) / len(ws)
        for i, w_text in enumerate(ws):
            words.append({
                "w": w_text,
                "s": s + i * dur,
                "e": s + (i + 1) * dur,
            })
    return words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--groq-key", required=True)
    ap.add_argument("--model", default="whisper-large-v3-turbo")
    ap.add_argument("--language", default="auto", choices=["auto", "hi", "en"])
    a = ap.parse_args()

    vid = a.video
    print(f"Video: {vid}")
    print(f"Language mode: {a.language}")

    # Resolve language
    if a.language == "auto":
        print("Detecting language from 3 audio samples...")
        resolved_lang = detect_language(vid, a.groq_key, a.model)
    else:
        resolved_lang = a.language
        print(f"Using fixed language: {resolved_lang}")

    # Hindi hint only for Hindi
    prompt = HINDI_HINT if resolved_lang == "hi" else None
    if prompt:
        print("Using Hindi gaming words prompt")

    chunks = split_audio_chunks(vid)
    all_words = []
    transcript_parts = []

    for i, (cpath, s, e) in enumerate(chunks):
        print(f"Transcribing chunk {i+1}/{len(chunks)} ({s:.1f}s–{e:.1f}s)…")
        resp = groq_post(cpath, a.groq_key, a.model, resolved_lang, prompt)
        segs = resp.get("segments", [])
        words = synthesize_words(segs, chunk_offset=s)
        all_words.extend(words)
        transcript_parts.append(resp.get("text", ""))

        try:
            os.remove(cpath)
        except Exception:
            pass

    transcript_json = {
        "words": all_words,
        "text": " ".join(transcript_parts),
        "language": resolved_lang,
    }
    out_dir = os.path.dirname(vid) or "."
    with open(os.path.join(out_dir, "transcript.json"), "w", encoding="utf-8") as f:
        json.dump(transcript_json, f, ensure_ascii=False, indent=2)

    with open(os.path.join(out_dir, "transcript.txt"), "w", encoding="utf-8") as f:
        f.write(" ".join(transcript_parts))

    print(f"✓ transcript.json + transcript.txt written ({len(all_words)} words, language={resolved_lang})")


if __name__ == "__main__":
    main()
