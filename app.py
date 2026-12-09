import os
import re
import tempfile
from urllib.parse import urlparse

from flask import Flask, render_template, request, send_file, flash, redirect, url_for
import yt_dlp

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-before-deploying")

# Starter allowlist. Support varies by platform and may change over time.
ALLOWED_DOMAINS = {
    "youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com",
    "tiktok.com", "www.tiktok.com", "vm.tiktok.com",
    "instagram.com", "www.instagram.com",
    "facebook.com", "www.facebook.com", "fb.watch",
    "x.com", "www.x.com", "twitter.com", "www.twitter.com",
    "pinterest.com", "www.pinterest.com", "pin.it",
}
MAX_FILESIZE = 100 * 1024 * 1024  # 100 MB


def valid_media_url(value: str) -> bool:
    """Accept only HTTP(S) URLs on the explicitly listed public platforms."""
    try:
        parsed = urlparse(value.strip())
        host = (parsed.hostname or "").lower()
        return (
            parsed.scheme in ("http", "https")
            and host in ALLOWED_DOMAINS
            and parsed.username is None
            and parsed.password is None
        )
    except ValueError:
        return False


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/download")
def download():
    media_url = request.form.get("url", "").strip()

    if not valid_media_url(media_url):
        flash("URL tidak valid atau platform belum didukung. Gunakan tautan publik dari platform yang tersedia.", "error")
        return redirect(url_for("index"))

    # A fresh temporary directory is created for every request.
    temp_dir = tempfile.mkdtemp(prefix="media_downloader_")
    output_template = os.path.join(temp_dir, "%(title).80B-%(id)s.%(ext)s")

    options = {
        "outtmpl": output_template,
        "format": "best[ext=mp4]/best",
        "noplaylist": True,
        "max_filesize": MAX_FILESIZE,
        "socket_timeout": 15,
        "retries": 1,
        "quiet": True,
        "no_warnings": True,
        "restrictfilenames": True,
        "ignoreerrors": False,
        # Intentionally do not use browser cookies, login sessions, or proxies.
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(media_url, download=True)
            if not info:
                raise ValueError("Media tidak ditemukan atau tidak dapat diakses.")

        candidates = [
            os.path.join(temp_dir, name)
            for name in os.listdir(temp_dir)
            if os.path.isfile(os.path.join(temp_dir, name))
        ]
        if not candidates:
            raise ValueError("Platform tidak menyediakan file yang dapat diunduh.")

        file_path = max(candidates, key=os.path.getsize)
        if os.path.getsize(file_path) > MAX_FILESIZE:
            raise ValueError("Ukuran file melebihi batas 100 MB.")

        download_name = os.path.basename(file_path)

        response = send_file(
            file_path,
            as_attachment=True,
            download_name=download_name,
            conditional=True,
        )

        def cleanup():
            try:
                for name in os.listdir(temp_dir):
                    os.remove(os.path.join(temp_dir, name))
                os.rmdir(temp_dir)
            except OSError:
                pass

        response.call_on_close(cleanup)
        return response

    except Exception as exc:
        # Do not expose internal stack traces to visitors.
        try:
            for name in os.listdir(temp_dir):
                os.remove(os.path.join(temp_dir, name))
            os.rmdir(temp_dir)
        except OSError:
            pass

        app.logger.warning("Download failed: %s", exc)
        flash("Gagal mengunduh. Pastikan tautan bersifat publik, didukung, dan kontennya boleh kamu unduh.", "error")
        return redirect(url_for("index"))


if __name__ == "__main__":
    # Local development only. Use a production WSGI server when deploying.
    app.run(host="127.0.0.1", port=5000, debug=False)
