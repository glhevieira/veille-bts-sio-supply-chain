import datetime
import json
import os
import urllib.error
import urllib.request

api_key = os.environ.get("GROQ_API_KEY", "").strip()

with open("digest-hebdo.md", "r", encoding="utf-8") as f:
    contenu_complet = f.read()

# On ne résume que la section la plus récente (avant le premier séparateur ---)
premier_bloc = contenu_complet.split("\n---\n", 1)[0].strip()

date_str = datetime.date.today().isoformat()

if "Aucune nouvelle correspondance" in premier_bloc or not api_key:
    resume = "Aucun nouvel article à résumer cette semaine."
else:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "VeilleBTSSIO/1.0",
    }

    def pick_model() -> str:
        req_models = urllib.request.Request(
            "https://api.groq.com/openai/v1/models",
            headers={"Authorization": f"Bearer {api_key}", "User-Agent": "VeilleBTSSIO/1.0"},
        )
        with urllib.request.urlopen(req_models, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        ids = [m.get("id", "") for m in data.get("data", []) if m.get("id")]
        for preferred in (
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "gemma2-9b-it",
            "mixtral-8x7b-32768",
        ):
            if preferred in ids:
                return preferred
        for mid in ids:
            low = mid.lower()
            if "whisper" not in low and "guard" not in low and "embed" not in low:
                return mid
        raise RuntimeError(f"Aucun modèle texte trouvé parmi : {ids}")

    model = pick_model()
    print(f"Modèle Groq sélectionné : {model}")

    prompt = (
        "Tu es un assistant de veille technologique pour un étudiant en BTS SIO option SLAM. "
        "Son sujet est : « La sécurité de la chaîne d'approvisionnement logicielle (Software Supply Chain Security) "
        "face au Cyber Resilience Act (CRA) ».\n\n"
        "À partir des articles de cette semaine, rédige en français un résumé clair et structuré :\n"
        "1. Commence par une synthèse globale de 4 à 5 lignes sur les tendances de la semaine.\n"
        "2. Pour chaque article pertinent, rédige un bloc avec :\n"
        "   - Un tag exact parmi : [MENACE SUPPLY CHAIN], [OUTIL / REMÉDIATION] ou [CRA / CONFORMITÉ]\n"
        "   - Le titre cliquable\n"
        "   - Ce qu'il s'est passé / ce que présente l'article (3 à 4 lignes)\n"
        "   - L'impact concret pour un développeur SLAM et le lien avec le CRA ou la sécurisation des dépendances (2 à 3 lignes).\n\n"
        f"Articles collectés :\n{premier_bloc}"
    )

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
    }

    url = "https://api.groq.com/openai/v1/chat/completions"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            choice = (data.get("choices") or [{}])[0]
            message = choice.get("message") or {}
            resume = (message.get("content") or "").strip()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Erreur HTTP {e.code} sur {url} (modèle {model}) : {body}") from e

    if not resume:
        resume = (
            f"La réponse du modèle `{model}` est arrivée vide cette semaine. "
            "Consulte directement `digest-hebdo.md`."
        )

nouveau_resume_bloc = f"# Résumé de la veille — {date_str}\n\n{resume}"

ancien_resume = ""
if os.path.exists("resume-hebdo.md"):
    with open("resume-hebdo.md", "r", encoding="utf-8") as old:
        ancien_resume = old.read().strip()

with open("resume-hebdo.md", "w", encoding="utf-8") as out:
    if ancien_resume and "Aucun nouvel article à résumer" not in ancien_resume:
        out.write(f"{nouveau_resume_bloc}\n\n---\n\n{ancien_resume}\n")
    else:
        out.write(nouveau_resume_bloc + "\n")
