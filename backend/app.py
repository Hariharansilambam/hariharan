from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from engine.music_engine import build_music
from engine.audio_engine import render_audio
import os
import uuid

app = Flask(__name__)
CORS(app)

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "running"}), 200

@app.route("/gen", methods=["POST"])
def generate():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON payload provided"}), 400

    music_data = build_music(data)
    filename = f"{uuid.uuid4()}.wav"
    path = os.path.join(OUTPUT_DIR, filename)
    render_audio(music_data, path)

    return send_file(path, mimetype="audio/wav", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
