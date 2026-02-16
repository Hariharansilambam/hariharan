from flask import Flask, render_template, request, send_file
import os
from engine.singing_engine import sing

app = Flask(__name__)

# 72 Melakarta Ragas
ragas = [
"1 - Kanakangi","2 - Ratnangi","3 - Ganamurti","4 - Vanaspati",
"5 - Manavati","6 - Tanarupi","7 - Senavati","8 - Hanumatodi",
"9 - Dhenuka","10 - Natakapriya","11 - Kokilapriya","12 - Rupavati",
"13 - Gayakapriya","14 - Vakulabharanam","15 - Mayamalavagowla",
"16 - Chakravakam","17 - Suryakantam","18 - Hatakambari",
"19 - Jhankaradhwani","20 - Natabhairavi","21 - Keeravani",
"22 - Kharaharapriya","23 - Gowrimanohari","24 - Varunapriya",
"25 - Mararanjani","26 - Charukesi","27 - Sarasangi",
"28 - Harikambhoji","29 - Dheerasankarabharanam",
"30 - Naganandini","31 - Yagapriya","32 - Ragavardhini",
"33 - Gangeyabhushani","34 - Vagadheeswari","35 - Shulini",
"36 - Chalanata","37 - Salagam","38 - Jalarnavam",
"39 - Jhalavarali","40 - Navaneetam","41 - Pavani",
"42 - Raghupriya","43 - Gavambodhi","44 - Bhavapriya",
"45 - Shubhapantuvarali","46 - Shadvidhamargini",
"47 - Suvarnangi","48 - Divyamani","49 - Dhavalambari",
"50 - Namanarayani","51 - Kamavardhini","52 - Ramapriya",
"53 - Gamanashrama","54 - Vishwambari","55 - Shamalangi",
"56 - Shanmukhapriya","57 - Simhendramadhyamam",
"58 - Hemavati","59 - Dharmavati","60 - Neetimati",
"61 - Kantamani","62 - Rishabhapriya","63 - Latangi",
"64 - Vachaspati","65 - Mechakalyani","66 - Chitrambari",
"67 - Sucharitra","68 - Jyotiswarupini","69 - Dhatuvardhini",
"70 - Nasikabhushani","71 - Kosalam","72 - Rasikapriya"
]

# Major Talas
talas = [
"Adi", "Rupaka", "Jhampa", "Triputa",
"Dhruva", "Matya", "Ata",
"Mishra Chapu", "Khanda Chapu", "Tisra Chapu"
]

# Common Gamakas
gamakas = [
"None", "Kampita", "Jaru", "Nokku",
"Spurita", "Pratyahata", "Andolana",
"Orikkai", "Kampitam", "Meend"
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        ragas=ragas,
        talas=talas,
        gamakas=gamakas
    )

@app.route("/sing", methods=["POST"])
def sing_api():
    try:
        lyrics = request.form.get("lyrics")
        raga_text = request.form.get("raga")
        tala = request.form.get("tala")
        gamaka = request.form.get("gamaka")
        tempo = int(request.form.get("tempo"))

        if not lyrics.strip():
            return "Please enter lyrics!"

        raga_number = int(raga_text.split(" - ")[0])

        file_path = sing(raga_number, lyrics, tala, tempo, gamaka)
        filename = os.path.basename(file_path)

        return f"""
        <h2>Song Generated Successfully 🎵</h2>
        <p><b>Raga:</b> {raga_text}</p>
        <p><b>Tala:</b> {tala}</p>
        <p><b>Gamaka:</b> {gamaka}</p>
        <p><b>Lyrics:</b> {lyrics}</p>
        <a href="/download/{filename}">Download WAV File</a>
        <br><br>
        <a href="/">Generate Another</a>
        """

    except Exception as e:
        return f"Error: {str(e)}"

@app.route("/download/<filename>")
def download_file(filename):
    path = os.path.join("outputs", filename)
    return send_file(path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
