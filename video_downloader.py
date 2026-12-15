import os
import yt_dlp
from tqdm import tqdm


def make_progress_hook():
    """Create a tqdm progress hook that cleanly resets across video and audio streams."""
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
                    desc="Downloading Video",
                )
            downloaded = d.get("downloaded_bytes", 0)
            pbar.update(max(0, downloaded - pbar.n))
        elif d["status"] == "finished" and pbar is not None:
            pbar.close()
            pbar = None

    return progress_hook


def download_video(url: str, save_path: str) -> str:
    """Download the highest-resolution YouTube video + audio and merge into MKV."""
    os.makedirs(save_path, exist_ok=True)

    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "format_sort": ["res", "fps", "tbr", "size"],
        "outtmpl": os.path.join(save_path, "%(title)s.%(ext)s"),
        "progress_hooks": [make_progress_hook()],
        "merge_output_format": "mkv",
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        base, _ = os.path.splitext(filename)
        return f"{base}.mkv"


if __name__ == "__main__":
    video_url = input("Enter YouTube video URL: ").strip()
    default_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads", "video")
    save_dir = os.environ.get("YT_DOWNLOAD_DIR", default_dir)

    output_file = download_video(video_url, save_dir)
    print(f"Downloaded best-quality video at: {output_file}")
