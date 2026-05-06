# ═══════════════════════════════════════
#         ARIS — Application Principale
#    Abdoul's Réseau Intelligent System
# ═══════════════════════════════════════

from flask import Flask, render_template, request, jsonify
from modules.brain import aris_think, reset_historique, detecter_domaine
from modules.memory import init_memory, save_memory, get_memory, clear_memory
from config import *

app = Flask(__name__)

# Initialiser la mémoire au démarrage
init_memory()

@app.route("/")
def index():
    """Page principale ARIS"""
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    """ARIS répond à une question"""
    data = request.get_json()
    question = data.get("question", "")

    if not question:
        return jsonify({
            "reponse": "Je n'ai pas compris, Mr. Abdoul Nasser.",
            "domaine": "general"
        })

    # Détecter le domaine
    domaine = detecter_domaine(question)

    # ARIS réfléchit
    reponse = aris_think(question)

    # Sauvegarder dans la mémoire
    save_memory(question, reponse, domaine)

    return jsonify({
        "reponse": reponse,
        "domaine": domaine
    })

@app.route("/memory", methods=["GET"])
def memory():
    """Afficher la mémoire d'ARIS"""
    conversations = get_memory()
    return jsonify({"conversations": conversations})

@app.route("/reset", methods=["POST"])
def reset():
    """Réinitialiser la conversation"""
    reset_historique()
    return jsonify({"status": "Conversation réinitialisée ✅"})

@app.route("/clear", methods=["POST"])
def clear():
    """Effacer toute la mémoire"""
    clear_memory()
    return jsonify({"status": "Mémoire effacée ✅"})

if __name__ == "__main__":
    print("=" * 45)
    print("  ARIS — Abdoul's Réseau Intelligent System")
    print("  Bonjour Mr. Abdoul Nasser !")
    print("  Système en ligne sur http://localhost:5000")
    print("=" * 45)
    app.run(
        host=FLASK_HOST,
        port=FLASK_PORT,
        debug=FLASK_DEBUG
    )
    