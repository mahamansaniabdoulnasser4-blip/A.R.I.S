// ═══════════════════════════════════════
//         ARIS — Script Interface
//    Créé par Abdoul Nasser Mahaman
//    Sani Maman Ali Tarno
// ═══════════════════════════════════════

// Utilisateur actuel
let utilisateurActuel = "abdoul";

// Horloge
function updateHorloge() {
    const now = new Date();
    const h = String(now.getHours()).padStart(2, '0');
    const m = String(now.getMinutes()).padStart(2, '0');
    const s = String(now.getSeconds()).padStart(2, '0');
    document.getElementById("horloge").textContent = `${h}:${m}:${s}`;
}
setInterval(updateHorloge, 1000);
updateHorloge();

// Météo Dakar
async function getMeteo() {
    try {
        const res = await fetch("https://wttr.in/Dakar?format=%C+%t");
        const text = await res.text();
        document.getElementById("meteo").textContent = `📍 Dakar — ${text}`;
    } catch {
        document.getElementById("meteo").textContent = "📍 Dakar, Sénégal";
    }
}
getMeteo();

// Auto resize textarea
function autoResize(el) {
    el.style.height = "auto";
    el.style.height = el.scrollHeight + "px";
}

// Détecter utilisateur
function detecterUtilisateur(question) {
    if (question.toLowerCase().includes("ici balde")) {
        utilisateurActuel = "balde";
        document.getElementById("nom-utilisateur").textContent = "Balde";
        document.querySelector(".user-avatar").textContent = "BA";
    } else {
        utilisateurActuel = "abdoul";
        document.getElementById("nom-utilisateur").textContent = "Mr. Abdoul Nasser";
        document.querySelector(".user-avatar").textContent = "AN";
    }
}

// Nom affiché
function getNomUtilisateur() {
    return utilisateurActuel === "balde" ? "Balde" : "Mr. Abdoul Nasser";
}

// Initiales avatar
function getInitiales() {
    return utilisateurActuel === "balde" ? "BA" : "AN";
}

// SVG Logo ARIS
const logoSVG = `
    <svg width="20" height="20" viewBox="0 0 36 36" fill="none">
        <circle cx="18" cy="18" r="4" fill="white"/>
        <circle cx="6" cy="10" r="3" fill="white" opacity="0.7"/>
        <circle cx="30" cy="10" r="3" fill="white" opacity="0.7"/>
        <circle cx="6" cy="26" r="3" fill="white" opacity="0.7"/>
        <circle cx="30" cy="26" r="3" fill="white" opacity="0.7"/>
        <line x1="18" y1="18" x2="6" y2="10" stroke="white" stroke-width="1" opacity="0.5"/>
        <line x1="18" y1="18" x2="30" y2="10" stroke="white" stroke-width="1" opacity="0.5"/>
        <line x1="18" y1="18" x2="6" y2="26" stroke="white" stroke-width="1" opacity="0.5"/>
        <line x1="18" y1="18" x2="30" y2="26" stroke="white" stroke-width="1" opacity="0.5"/>
    </svg>
`;

// Envoyer message
function envoyer() {
    const input = document.getElementById("question");
    const question = input.value.trim();
    if (!question) return;

    detecterUtilisateur(question);
    ajouterMessage(question, "user");
    input.value = "";
    input.style.height = "auto";
    activerVocal(true);
    ajouterChargement();

    fetch("/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: question })
    })
    .then(res => res.json())
    .then(data => {
        supprimerChargement();
        activerVocal(false);
        ajouterMessage(data.reponse, "aris", data.domaine);
    })
    .catch(() => {
        supprimerChargement();
        activerVocal(false);
        ajouterMessage("❌ Erreur de connexion avec ARIS.", "aris");
    });
}

function ajouterMessage(texte, type, domaine = "") {
    const chat = document.getElementById("chat");
    const div = document.createElement("div");
    div.classList.add("message", type);

    const domaineHTML = domaine ? `<div class="domaine-badge">⚡ ${domaine}</div>` : "";
    const contenu = type === "aris" ? marked.parse(texte) : texte;

    if (type === "aris") {
        div.innerHTML = `
            <div class="msg-avatar-logo">${logoSVG}</div>
            <div class="msg-content">
                <div class="msg-name">ARIS</div>
                <div class="msg-bubble">${contenu}</div>
                ${domaineHTML}
            </div>
        `;
    } else {
        div.innerHTML = `
            <div class="msg-avatar-user">${getInitiales()}</div>
            <div class="msg-content">
                <div class="msg-name">${getNomUtilisateur()}</div>
                <div class="msg-bubble">${contenu}</div>
            </div>
        `;
    }

    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function ajouterChargement() {
    const chat = document.getElementById("chat");
    const div = document.createElement("div");
    div.classList.add("message", "aris");
    div.id = "chargement";
    div.innerHTML = `
        <div class="msg-avatar-logo">${logoSVG}</div>
        <div class="msg-content">
            <div class="msg-name">ARIS</div>
            <div class="msg-bubble">
                <span class="typing">
                    <span></span>
                    <span></span>
                    <span></span>
                </span>
            </div>
        </div>
    `;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function supprimerChargement() {
    const c = document.getElementById("chargement");
    if (c) c.remove();
}

function activerVocal(actif) {
    document.querySelectorAll(".vocal-bar").forEach(b => {
        if (actif) b.classList.add("active");
        else b.classList.remove("active");
    });
}

async function resetConversation() {
    await fetch("/reset", { method: "POST" });
    utilisateurActuel = "abdoul";
    document.getElementById("nom-utilisateur").textContent = "Mr. Abdoul Nasser";
    document.querySelector(".user-avatar").textContent = "AN";
    document.getElementById("chat").innerHTML = `
        <div class="message aris">
            <div class="msg-avatar-logo">${logoSVG}</div>
            <div class="msg-content">
                <div class="msg-name">ARIS</div>
                <div class="msg-bubble">Bismillah ! Bonjour <strong>Mr. Abdoul Nasser</strong> ! Comment puis-je vous aider ? 🦾</div>
            </div>
        </div>
    `;
}