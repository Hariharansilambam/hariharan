const MELAKARTA_RAGAS = [
 [1,"Kanakangi"], [2,"Ratnangi"], [3,"Ganamoorthi"], [4,"Vanaspati"],
 [5,"Manavati"], [6,"Tanarupi"], [7,"Senavati"], [8,"Hanumatodi"],
 [9,"Dhenuka"], [10,"Natakapriya"], [11,"Kokilapriya"], [12,"Rupavati"],
 [13,"Gayakapriya"], [14,"Vakulabharanam"], [15,"Mayamalavagowla"],
 [16,"Chakravakam"], [17,"Suryakantam"], [18,"Hatakambari"],
 [19,"Jhankaradhwani"], [20,"Natabhairavi"], [21,"Keeravani"],
 [22,"Kharaharapriya"], [23,"Gourimanohari"], [24,"Varunapriya"],
 [25,"Mararanjani"], [26,"Charukesi"], [27,"Sarasangi"],
 [28,"Harikambhoji"], [29,"Dheerasankarabharanam"],
 [30,"Naganandini"], [31,"Yagapriya"], [32,"Ragavardhini"],
 [33,"Gangeyabhushani"], [34,"Vagadheeswari"], [35,"Shulini"],
 [36,"Chalanata"], [37,"Salagam"], [38,"Jalarnavam"],
 [39,"Jhalavarali"], [40,"Navaneetam"], [41,"Pavani"],
 [42,"Raghupriya"], [43,"Gavambhodi"], [44,"Bhavapriya"],
 [45,"Shubhapantuvarali"], [46,"Shadvidamargini"],
 [47,"Suvarnangi"], [48,"Divyamani"], [49,"Dhavalambari"],
 [50,"Namanarayani"], [51,"Kamavardhini"],
 [52,"Ramapriya"], [53,"Gamanashrama"], [54,"Vishwambari"],
 [55,"Shamalangi"], [56,"Shanmukhapriya"],
 [57,"Simhendramadhyamam"], [58,"Hemavati"],
 [59,"Dharmavati"], [60,"Neetimati"],
 [61,"Kantamani"], [62,"Rishabhapriya"],
 [63,"Latangi"], [64,"Vachaspati"],
 [65,"Kalyani"], [66,"Chitrambari"],
 [67,"Sucharitra"], [68,"Jyotiswarupini"],
 [69,"Dhatuvardhini"], [70,"Nasikabhushani"],
 [71,"Kosalam"], [72,"Rasikapriya"]
];

const TALAMS = ["Adi","Rupaka","Misra Chapu","Khanda Chapu","Triputa","Ata","Eka"];
const GAMAKAS = ["Plain","Kampita","Jaru","Spurita","Pratyahata","Nokku","Vali","Kurula","Ahata","Mudrita","Namita","Sphurita","Tiripa","Khandika","Orikkai"];

function populate() {
    const r = document.getElementById("ragam");
    MELAKARTA_RAGAS.forEach(x => {
        let o = document.createElement("option");
        o.value = x[0];
        o.text = `${x[0]}. ${x[1]}`;
        r.appendChild(o);
    });

    TALAMS.forEach(x => {
        let o = document.createElement("option");
        o.text = x;
        document.getElementById("talam").appendChild(o);
    });

    GAMAKAS.forEach(x => {
        let o = document.createElement("option");
        o.text = x;
        document.getElementById("gamaka").appendChild(o);
    });
}

function generate() {
    alert("Request sent to backend (Neural Singer)");
}

document.getElementById("tempo").oninput = e =>
    document.getElementById("tempoVal").innerText = e.target.value;

document.getElementById("pitch").oninput = e =>
    document.getElementById("pitchVal").innerText = e.target.value;

window.onload = populate;
