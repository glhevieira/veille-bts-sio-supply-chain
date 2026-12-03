import datetime
import re
import feedparser

feedparser.USER_AGENT = "Mozilla/5.0 (compatible; VeilleBTSSIO/1.0)"

# Mots-clés ciblés sur ton sujet SLAM + CRA
KEYWORDS = [
    "supply chain", "npm", "pypi", "composer", "maven", "nuget", "cargo",
    "sbom", "cyclonedx", "spdx", "cyber resilience", "cra", "nis2", "nis 2",
    "typosquatting", "dependency", "dépendance", "dependabot",
    "malicious package", "paquet malveillant", "open source"
]

with open("sources.txt", "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip() and not line.startswith("#")]

items = []
seen_links = set()

for url in urls:
    feed = feedparser.parse(url)
    for entry in feed.entries[:20]:
        title = entry.get("title", "").strip()
        link = entry.get("link", "").strip()
        raw_summary = entry.get("summary", "")
        clean_summary = re.sub(r"<[^>]+>", " ", raw_summary)
        clean_summary = re.sub(r"\s+", " ", clean_summary).strip()

        text = f"{title} {clean_summary}".lower()
        if link not in seen_links and any(kw in text for kw in KEYWORDS):
            seen_links.add(link)
            items.append((title, link, clean_summary[:600]))

# On garde les 12 plus pertinents pour un résumé clair et sans bruit
items = items[:12]

date_str = datetime.date.today().isoformat()
with open("digest-hebdo.md", "w", encoding="utf-8") as out:
    out.write(f"# Veille automatique — {date_str}\n\n")
    if not items:
        out.write("Aucune nouvelle correspondance détectée cette semaine.\n")
    else:
        for title, link, summary in items:
            out.write(f"### [{title}]({link})\n")
            out.write(f"{summary}\n\n")
