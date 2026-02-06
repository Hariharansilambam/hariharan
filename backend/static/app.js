const canvas = document.getElementById("pitchCanvas");
const ctx = canvas.getContext("2d");

const advToggle = document.getElementById("advancedMode");
const advControls = document.getElementById("advancedControls");

advToggle.onchange = () => {
    advControls.style.display = advToggle.checked ? "block" : "none";
    drawPitchCurve();
};

["pitch","tempo","gamaka","gamakaIntensity"].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.oninput = drawPitchCurve;
});

function drawPitchCurve() {
    ctx.clearRect(0,0,canvas.width,canvas.height);

    const basePitch = parseFloat(document.getElementById("pitch").value);
    const tempo = parseFloat(document.getElementById("tempo").value);
    const gamaka = document.getElementById("gamaka").value;
    const intensity = document.getElementById("gamakaIntensity")?.value || 5;

    ctx.beginPath();
    ctx.moveTo(0, canvas.height/2);

    for (let x=0; x<canvas.width; x++) {
        let y = canvas.height/2;

        if (gamaka === "kampita") {
            y += Math.sin(x * 0.05 * tempo) * intensity * 3;
        }
        else if (gamaka === "jaru") {
            y += (x/canvas.width) * intensity * 4;
        }
        else if (gamaka === "nokku") {
            y += Math.sin(x * 0.1) * intensity * 2;
        }

        ctx.lineTo(x, y);
    }

    ctx.strokeStyle = "#0077cc";
    ctx.lineWidth = 2;
    ctx.stroke();
}
drawPitchCurve();
