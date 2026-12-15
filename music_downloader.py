import os
import yt_dlp
from tqdm import tqdm


def make_progress_hook():
    """Create a tqdm progress hook that safely handles stream transitions."""
    pbar = None

    def progress_hook(d):
        nonlocal pbar
        if d["status"] == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate")
            if pbar is None:
                pbar = tqdm(
                    total=total,
                    unit="B",
                    unit_scale=True,
                    desc="Downloading Audio",
                )
            downloaded = d.get("downloaded_bytes", 0)
            pbar.update(max(0, downloaded - pbar.n))
        elif d["status"] == "finished" and pbar is not None:
            pbar.close()
            pbar = None

    return progress_hook


def download_music(url: str, save_path: str) -> str:
    """Download the highest-bitrate YouTube audio stream and convert it to lossless FLAC."""
    os.makedirs(save_path, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "format_sort": ["abr", "size"],
        "outtmpl": os.path.join(save_path, "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "flac",
                "preferredquality": "0",
            }
        ],
        "progress_hooks": [make_progress_hook()],
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = ydl.prepare_filename(info)
        base, _ = os.path.splitext(title)
        return f"{base}.flac"


if __name__ == "__main__":
    video_url = input("Enter YouTube video or music URL: ").strip()
    default_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", "music")
    save_dir = os.environ.get("YT_DOWNLOAD_DIR", default_dir)

    output_file = download_music(video_url, save_dir)
    print(f"Downloaded lossless music at: {output_file}")
