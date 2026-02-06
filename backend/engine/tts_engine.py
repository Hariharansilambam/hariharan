import pyttsx3
import os

def lyrics_to_speech(text, output_path):
    engine = pyttsx3.init()
    engine.setProperty("rate", 120)
    engine.setProperty("volume", 1.0)

    engine.save_to_file(text, output_path)
    engine.runAndWait()

    return os.path.exists(output_path)
