import os
import urllib.request
import json

api_key = os.environ.get("GROQ_API_KEY", "").strip()

with open("digest-hebdo.md", "r", encoding="utf-8") as f:
    contenu = f.read()

if "Aucune nouvelle correspondance" in contenu or not api_key:
    with open("resume-hebdo.md", "w", encoding="utf-8") as out:
        out.write("# Résumé de la veille\n\nAucun nouvel article à résumer cette semaine.\n")
    raise SystemExit(0)

prompt = (
    "Tu es un assistant de veille technologique pour un étudiant en BTS SIO option SLAM. "
    "Son sujet est : « La sécurité de la chaîne d'approvisionnement logicielle (Software Supply Chain Security) "
    "face au Cyber Resilience Act (CRA) ».\n\n"
    "À partir des articles suivants, rédige en français un résumé clair, structuré et agréable à lire :\n"
    "1. Commence par une synthèse globale de 4 à 5 lignes sur les tendances de la semaine.\n"
    "2. Pour chaque article vraiment pertinent, écris un paragraphe détaillé (5 à 7 lignes) avec :\n"
    "   - Le titre cliquable\n"
    "   - Ce qu'il s'est passé / ce que présente l'article\n"
    "   - L'impact concret pour un développeur SLAM et le lien avec le CRA ou la sécurisation des dépendances.\n\n"
    f"Articles collectés :\n{contenu}"
)

payload = {
    "model": "llama-3.3-70b-versatile",
    "messages": [{"role": "user", "content": prompt}],
    "temperature": 0.3
}

req = urllib.request.Request(
    "https://api.groq.com/openai/v1/chat/completions",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "VeilleBTSSIO/1.0"
    }
)

with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))
    resume = data["choices"][0]["message"]["content"]

with open("resume-hebdo.md", "w", encoding="utf-8") as out:
    out.write(resume + "\n")
