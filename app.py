from flask import Flask, render_template, request
import os
from flask import send_file

from modules.video_processor import process_video

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_video():

    if "video" not in request.files:
        return "No file uploaded"

    file = request.files["video"]

    if file.filename == "":
        return "No file selected"

    video_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(video_path)

    result = process_video(video_path)

    return f"Video processed successfully.<br>{result}"
@app.route(
    "/download/highlights"
)
def download_highlights():

    return send_file(
        "outputs/ai_highlights.mp4",
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)