# YouTube Best-Quality Downloader (Music FLAC & Video MKV)

> [!IMPORTANT]
> **Educational Purpose Only:** This project is provided strictly for **educational and Python learning purposes only** (demonstrating `yt-dlp`, `FFmpeg`, and `tqdm` integration). Do not use these scripts to download copyrighted material or violate YouTube's Terms of Service. Only test or use this code on content you own, have explicit permission to download, or that is freely licensed.

Two lightweight Python scripts powered by **yt-dlp**, **FFmpeg**, and **tqdm** to explore audio and video stream selection and FFmpeg post-processing in Python.

## Included Scripts

| Script | Purpose | Format & Quality | Default Output Folder |
| --- | --- | --- | --- |
| `music_downloader.py` | Audio / Music Downloader | Best audio stream extracted to lossless **FLAC** (`preferredquality: 0`) | `./downloads/music/` |
| `video_downloader.py` | Video Downloader | Best video + best audio (`res`, `fps`, `tbr`, `size`) merged into **MKV** | `./downloads/video/` |

---

## Prerequisites

1. **Python 3.9+**
2. **FFmpeg** (required for merging video+audio streams into `.mkv` and converting audio to `.flac`):
   - **Windows (winget):**
     ```powershell
     winget install Gyan.FFmpeg
     ```
   - **macOS (Homebrew):**
     ```bash
     brew install ffmpeg
     ```
   - **Linux (Debian/Ubuntu):**
     ```bash
     sudo apt update && sudo apt install -y ffmpeg
     ```
   Verify FFmpeg is on your `PATH`:
   ```bash
   ffmpeg -version
   ```

---

## Installation

```bash
git clone https://github.com/KINGSTABLE/yt-best-quality-downloader.git
cd yt-best-quality-downloader
pip install -r requirements.txt
```

*(Optional)* Use a virtual environment:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

---

## Usage

### 1. Download Best-Quality Music (FLAC)
```bash
python music_downloader.py
```
Paste a permitted YouTube video or music URL when prompted. The highest-bitrate audio stream is downloaded and converted to `.flac`.

### 2. Download Best-Quality Video (MKV)
```bash
python video_downloader.py
```
Paste a permitted YouTube video URL when prompted. The highest-resolution video stream and best audio stream are downloaded and merged into `.mkv` (supporting VP9/AV1 + Opus without quality loss).

### Custom Output Directory (Optional)
Set the `YT_DOWNLOAD_DIR` environment variable if you want files saved somewhere else:
```powershell
# PowerShell
$env:YT_DOWNLOAD_DIR = "D:\Media\YouTube"
python video_downloader.py
```
```bash
# bash / zsh
YT_DOWNLOAD_DIR="$HOME/Downloads/YouTube" python music_downloader.py
```

---

## Troubleshooting

- **`ffmpeg not found` / postprocessing error:** Install FFmpeg (see Prerequisites) and restart your terminal so `ffmpeg` is in `PATH`.
- **Slow or throttled downloads / format changes:** Update `yt-dlp` regularly:
  ```bash
  pip install -U yt-dlp
  ```
- **Playlists:** Both scripts set `noplaylist: True` so pasting a video URL inside a playlist downloads only that single track/video.

---

## Educational Purpose & Legal Disclaimer

This repository is intended **strictly for educational, research, and personal learning purposes only**.
- Downloading videos or audio from YouTube may violate YouTube's Terms of Service unless you have explicit permission from the content owner or YouTube provides a download feature for that content.
- Only use these scripts with content you own, hold distribution rights for, or that is in the public domain / Creative Commons.
- The author assumes no responsibility or liability for any misuse of this code.
