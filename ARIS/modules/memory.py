# ═══════════════════════════════════════
#         ARIS — Mémoire Long Terme
#    Abdoul's Réseau Intelligent System
#    Créé par Abdoul Nasser Mahaman
#    Sani Maman Ali Tarno
# ═══════════════════════════════════════

import sqlite3
import os
from datetime import datetime
from config import *

def init_memory():
    """Initialiser la base de données"""
    os.makedirs(os.path.dirname(MEMORY_PATH), exist_ok=True)

    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()

    # Table conversations (avec utilisateur)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            utilisateur TEXT DEFAULT 'abdoul',
            domaine TEXT,
            question TEXT,
            reponse TEXT
        )
    ''')

    # Table profils (mémoire qui tu es)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS profils (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            utilisateur TEXT,
            info TEXT,
            valeur TEXT
        )
    ''')

    conn.commit()
    conn.close()

    # Initialiser les profils
    init_profils()
    print("[ARIS] Mémoire initialisée ✅")

def init_profils():
    """Sauvegarder les profils des deux utilisateurs"""

    # Profil Abdoul Nasser (propriétaire et créateur)
    profil_abdoul = [
        ("nom_complet", "Abdoul Nasser Mahaman Sani Maman Ali Tarno"),
        ("age", "18 ans (né le 08/03/2008)"),
        ("ville_actuelle", "Dakar, Sénégal"),
        ("origine", "Niamey/Zinder, Niger"),
        ("religion", "Islam (musulman)"),
        ("etudes", "1ère année Réseaux Informatiques"),
        ("pc", "HP EliteBook 840 G3 (Windows 11, 8GB RAM)"),
        ("telephone", "Infinix Android"),
        ("langues", "Français, Anglais, Haoussa, Zarma"),
        ("personnalite", "Ambiverti, noctambule, chaos total"),
        ("passions", "Cybersécurité, IA, freelance, films, livres"),
        ("musique", "Nasheed islamique, Afrobeat, Rap/Hip-hop"),
        ("reseaux_sociaux", "Instagram, Facebook, LinkedIn, TikTok"),
        ("objectif", "Freelancer international (cyber, IA, web, réseaux)"),
        ("reve", "Niger → USA/Europe"),
        ("projet_principal", "ARIS — créé par Abdoul Nasser lui-même"),
        ("createur_aris", "Abdoul Nasser est le créateur et propriétaire d'ARIS"),
        ("statut", "Célibataire"),
        ("position_fratrie", "2ème de la fratrie"),
        ("logement", "Colocation étudiante à Dakar"),
    ]

    # Profil Balde (ami de confiance)
    profil_balde = [
        ("nom", "Balde"),
        ("relation", "Ami de confiance d'Abdoul Nasser"),
        ("religion", "Islam (musulman)"),
        ("langue_principale", "Français"),
        ("caractere", "Similaire à Abdoul Nasser"),
        ("acces", "Complet sauf infos perso d'Abdoul Nasser"),
    ]

    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()

    # Vider et réinitialiser les profils
    cursor.execute("DELETE FROM profils")

    # Insérer profil Abdoul
    for info, valeur in profil_abdoul:
        cursor.execute('''
            INSERT INTO profils (utilisateur, info, valeur)
            VALUES (?, ?, ?)
        ''', ("abdoul", info, valeur))

    # Insérer profil Balde
    for info, valeur in profil_balde:
        cursor.execute('''
            INSERT INTO profils (utilisateur, info, valeur)
            VALUES (?, ?, ?)
        ''', ("balde", info, valeur))

    conn.commit()
    conn.close()
    print("[ARIS] Profils Abdoul + Balde initialisés ✅")

def get_profil(utilisateur="abdoul"):
    """Récupérer le profil d'un utilisateur depuis la mémoire"""
    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT info, valeur FROM profils
        WHERE utilisateur = ?
    ''', (utilisateur,))
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return ""

    profil = "\nPROFIL MÉMORISÉ DE L'UTILISATEUR :\n"
    for info, valeur in rows:
        profil += f"• {info} : {valeur}\n"
    return profil

def get_historique(utilisateur="abdoul", limit=20):
    """Récupérer les dernières conversations pour mémoire long terme"""
    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT question, reponse FROM conversations
        WHERE utilisateur = ?
        ORDER BY id DESC
        LIMIT ?
    ''', (utilisateur, limit))
    rows = cursor.fetchall()
    conn.close()

    # Convertir en format Groq
    historique = []
    for question, reponse in reversed(rows):
        historique.append({"role": "user", "content": question})
        historique.append({"role": "assistant", "content": reponse})

    return historique

def save_memory(question, reponse, utilisateur="abdoul", domaine="general"):
    """Sauvegarder une conversation"""
    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO conversations (date, utilisateur, domaine, question, reponse)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        utilisateur,
        domaine,
        question,
        reponse
    ))
    conn.commit()
    conn.close()

def get_memory(limit=5):
    """Récupérer les dernières conversations"""
    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT date, utilisateur, domaine, question, reponse
        FROM conversations
        ORDER BY id DESC
        LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def clear_memory():
    """Effacer toute la mémoire des conversations"""
    conn = sqlite3.connect(MEMORY_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM conversations')
    conn.commit()
    conn.close()
    print("[ARIS] Mémoire effacée ✅")