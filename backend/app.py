from flask import Flask, request, send_file, jsonify, render_template
from engine.music_engine import build_music
from engine.audio_engine import render_audio
import os
import uuid

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


# 🔵 ONE AND ONLY RENDER
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


# 🔵 BACKGROUND API (NO RENDER)
@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    # 🔴 HARD GUARDS (ENGINE-SAFE)
    if "lyrics" not in data or not data["lyrics"].strip():
        return jsonify({"error": "Lyrics cannot be empty"}), 400

    try:
        sequence = build_music(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    if not sequence:
        return jsonify({"error": "Music generation failed"}), 500

    filename = f"{uuid.uuid4()}.wav"
    path = os.path.join(OUTPUT_DIR, filename)

    render_audio(sequence, path)

    return send_file(path, mimetype="audio/wav")


if __name__ == "__main__":
    app.run(debug=True)
