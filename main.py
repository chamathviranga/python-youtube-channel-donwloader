import yt_dlp


def download_channel(channel_url, output_folder="downloads"):
    # yt-dlp options
    ydl_opts = {
        "format": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
        "merge_output_format": "mp4",  # Merge video + audio into mp4
        "outtmpl": f"{output_folder}/%(title)s.%(ext)s",  # Save as video title
        "ignoreerrors": True,  # Skip unavailable videos
        "noplaylist": False,   # Allow downloading entire channel
        "progress_hooks": [lambda d: print(f"Status: {d['status']} - {d.get('filename', '')}")]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([channel_url])


if __name__ == "__main__":
    # Example: replace with your desired channel URL
    channel_link = "https://www.youtube.com/@ebolaman_/videos"
    download_channel(channel_link)
