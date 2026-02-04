function generate() {
    const data = {
        lyrics: document.getElementById("lyrics").value,
        ragam: document.getElementById("ragam").value,
        talam: document.getElementById("talam").value,
        gamaka: document.getElementById("gamaka").value,
        pitch: document.getElementById("pitch").value,
        tempo: document.getElementById("tempo").value
    };

    fetch("http://localhost:5000/api/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
    .then(response => {
        if (!response.ok) {
            return response.text().then(t => { throw new Error(t); });
        }
        return response.blob();
    })
    .then(blob => {
        const audioURL = URL.createObjectURL(blob);
        const audio = document.getElementById("audio");
        audio.src = audioURL;
        audio.play();
    })
    .catch(err => {
        console.error("Generate error:", err);
        alert("Failed to generate audio. Check console.");
    });
}
