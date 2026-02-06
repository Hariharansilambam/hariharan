from flask import Flask, request, render_template, send_file
from backend.engine.tts_engine import lyrics_to_speech
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    lyrics = request.form["lyrics"]
    output_path = "backend/outputs/lyrics_to_speech.wav"

    lyrics_to_speech(lyrics, output_path)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
