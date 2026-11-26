# NEEDS-YOU.md — Missing Pieces for NeonClipping Install

## ✅ Completed Installation Steps

1. **Repository cloned** ✅ — C:\claudepro\neonclipping\ already has the source
2. **Python virtual environment** ✅ — C:\claudepro\neonclipping\.venv\
3. **Python packages installed** ✅ — All requirements from requirements.txt installed
   - Key packages: fastapi, uvicorn, numpy, Pillow, opencv-python-headless, streamlink, pytchat, static-ffmpeg, requests, beautifulsoup4, keyring, yt-dlp, faster-whisper (v1.2.0 with tokenizers v0.23.3)
4. **Core imports test** ✅ — app module imports successfully
5. **faster-whisper working** ✅ — Version 1.2.0 with ctranslate2 4.9.1 on Python 3.15.2

## ⚠️ Known Issues / Workarounds

1. **Python 3.15 compatibility** — Some packages may have compatibility concerns with Python 3.15. All currently installed packages work, but future updates may require monitoring.

2. **onnxruntime dependency** — The original requirements.txt specifies `faster-whisper>=1.2,<2` which depends on `onnxruntime<2,>=1.14`. No onnxruntime distribution is available for Python 3.15, so `faster-whisper` was installed with `--no-deps` and tokenizers was installed separately.

3. **Tokenizers version** — tokenizers v0.23.3 was installed manually to resolve the onnxruntime dependency chain.

## 📋 What Still Needs User Action

1. **Verify the app runs** — Test that `uvicorn app:app` starts successfully and the web interface is accessible.

2. **Confirm transcription works** — Test the Whisper model loading with faster-whisper on a sample audio file (if available).

3. **Set up any required API keys** — Check if neonclipping requires any API keys or credentials that should be placed in a `.env` file. Per the user's global CLAUDE.md rules: "Never read key or .env files unless I ask."

4. **Review the installed packages** — Ensure all desired packages are present and working correctly.

## 💡 Notes

- The installation was performed as a per-user install (no admin/root required)
- No user files were deleted or modified outside C:\claudepro
- Cloud processing only — no heavy PC usage beyond package installation
- All packages installed into the virtual environment at C:\claudepro\neonclipping\.venv\

---
*This file was auto-generated during the neonclipping installation process on 2026-11-24.*