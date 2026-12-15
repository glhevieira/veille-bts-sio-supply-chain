import datetime
import os
import re
import feedparser

feedparser.USER_AGENT = "Mozilla/5.0 (compatible; VeilleBTSSIO/1.0)"

KEYWORDS = [
    "supply chain", "npm", "pypi", "composer", "maven", "nuget", "cargo",
    "sbom", "cyclonedx", "spdx", "cyber resilience", "cra", "nis2", "nis 2",
    "typosquatting", "dependency", "dépendance", "dependabot",
    "malicious package", "paquet malveillant", "open source", "chaîne d'approvisionnement",
    "vulnérabilité", "vulnerability", "enisa", "anssi", "cert-fr"
]

seen_file = "seen_links.txt"
seen_links = set()
if os.path.exists(seen_file):
    with open(seen_file, "r", encoding="utf-8") as f:
        seen_links = {line.strip() for line in f if line.strip()}

with open("sources.txt", "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip() and not line.startswith("#")]

items = []
new_links = []

for url in urls:
    feed = feedparser.parse(url)
    for entry in feed.entries[:20]:
        title = entry.get("title", "").strip()
        link = entry.get("link", "").strip()
        raw_summary = entry.get("summary", "")
        clean_summary = re.sub(r"<[^>]+>", " ", raw_summary)
        clean_summary = re.sub(r"\s+", " ", clean_summary).strip()

        text = f"{title} {clean_summary}".lower()
        if link and link not in seen_links and any(kw in text for kw in KEYWORDS):
            seen_links.add(link)
            new_links.append(link)
            items.append((title, link, clean_summary[:600]))

items = items[:12]

if new_links:
    with open(seen_file, "a", encoding="utf-8") as sf:
        for nl in new_links:
            sf.write(nl + "\n")

date_str = datetime.date.today().isoformat()
nouveau_bloc = f"# Veille automatique — {date_str}\n\n"
if not items:
    nouveau_bloc += "Aucune nouvelle correspondance détectée cette semaine.\n"
else:
    for title, link, summary in items:
        nouveau_bloc += f"### [{title}]({link})\n{summary}\n\n"

ancien_digest = ""
if os.path.exists("digest-hebdo.md"):
    with open("digest-hebdo.md", "r", encoding="utf-8") as df:
        ancien_digest = df.read().strip()

with open("digest-hebdo.md", "w", encoding="utf-8") as out:
    if ancien_digest:
        out.write(f"{nouveau_bloc.strip()}\n\n---\n\n{ancien_digest}\n")
    else:
        out.write(nouveau_bloc.strip() + "\n")
