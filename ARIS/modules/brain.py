# ═══════════════════════════════════════
#         ARIS — Cerveau Groq
#    Abdoul's Réseau Intelligent System
#    Créé par Abdoul Nasser Mahaman
#    Sani Maman Ali Tarno
# ═══════════════════════════════════════

from groq import Groq
from config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    PROFIL_ABDOUL,
    PROFIL_BALDE,
    MOTS_INFORMATIQUE,
    MOTS_TEMPS,
    MOTS_LOCALISATION
)
from modules.memory import get_profil, get_historique

# Client Groq
groq_client = Groq(api_key=GROQ_API_KEY)

# Historique conversation session actuelle
historique = []

# Utilisateur actuel
utilisateur_actuel = "abdoul"

def detecter_utilisateur(message):
    """Détecter qui parle"""
    global utilisateur_actuel
    message_lower = message.lower()
    if "ici balde" in message_lower:
        utilisateur_actuel = "balde"
        print("[ARIS] Utilisateur détecté : Balde")
        return "balde"
    else:
        utilisateur_actuel = "abdoul"
        print("[ARIS] Utilisateur détecté : Abdoul Nasser")
        return "abdoul"

def get_prompt_utilisateur():
    """Retourner le bon profil + mémoire selon utilisateur"""
    if utilisateur_actuel == "balde":
        profil_memoire = get_profil("balde")
        return PROFIL_BALDE + profil_memoire
    profil_memoire = get_profil("abdoul")
    return PROFIL_ABDOUL + profil_memoire

def detecter_domaine(question):
    """Détecter le domaine de la question"""
    question_lower = question.lower()
    if any(mot in question_lower for mot in MOTS_INFORMATIQUE):
        return "informatique"
    elif any(mot in question_lower for mot in MOTS_TEMPS):
        return "temps"
    elif any(mot in question_lower for mot in MOTS_LOCALISATION):
        return "localisation"
    else:
        return "general"

def aris_think(question):
    """Cerveau principal ARIS avec mémoire long terme"""
    global historique

    # Détecter utilisateur
    utilisateur = detecter_utilisateur(question)

    # Détecter domaine
    domaine = detecter_domaine(question)
    print(f"[ARIS] Domaine : {domaine} | Utilisateur : {utilisateur}")

    # Enrichir selon domaine
    if domaine == "informatique":
        prompt = f"[INFORMATIQUE] {question}"
    elif domaine == "temps":
        prompt = f"[TEMPS/DATE/FUSEAU HORAIRE] {question}"
    elif domaine == "localisation":
        prompt = f"[LOCALISATION/MÉTÉO] {question}"
    else:
        prompt = question

    try:
        # Charger historique long terme depuis SQLite
        historique_long_terme = get_historique(utilisateur, limit=20)

        # Construire messages
        messages = [{"role": "system", "content": get_prompt_utilisateur()}]

        # Ajouter historique long terme
        for msg in historique_long_terme:
            messages.append(msg)

        # Ajouter historique session actuelle
        for msg in historique[-10:]:
            messages.append(msg)

        # Ajouter question actuelle
        messages.append({"role": "user", "content": prompt})

        print(f"[ARIS] Groq activé pour {utilisateur}...")
        reponse = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages
        )

        texte = reponse.choices[0].message.content

        # Sauvegarder dans historique session
        historique.append({"role": "user", "content": prompt})
        historique.append({"role": "assistant", "content": texte})

        # Limiter historique session
        if len(historique) > 20:
            historique = historique[-20:]

        return texte

    except Exception as e:
        return f"❌ ARIS indisponible : {str(e)}"

def reset_historique():
    """Réinitialiser l'historique session"""
    global historique
    historique = []
    print("[ARIS] Historique réinitialisé ✅")