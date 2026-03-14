from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route("/")
def home():
    return "yt-dlp API running"

@app.route("/video")
def video():
    url = request.args.get("url")

    ydl_opts = {
        'quiet': True,
        'format': 'best'
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    return jsonify({
        "title": info.get("title"),
        "url": info.get("url")
    })