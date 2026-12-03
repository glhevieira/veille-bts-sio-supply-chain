import datetime
import feedparser

KEYWORDS = [
    "supply chain", "npm", "pypi", "composer", "maven",
    "sbom", "cyclonedx", "spdx", "cyber resilience", "cra",
    "typosquatting", "dependency confusion", "dependabot"
]

with open("sources.txt", "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

items = []
for url in urls:
    feed = feedparser.parse(url)
    for entry in feed.entries[:15]:
        title = entry.get("title", "")
        summary = entry.get("summary", "")
        link = entry.get("link", "")
        text = f"{title} {summary}".lower()
        if any(kw in text for kw in KEYWORDS):
            items.append((title.strip(), link.strip()))

date_str = datetime.date.today().isoformat()
with open("digest-hebdo.md", "w", encoding="utf-8") as out:
    out.write(f"# Veille automatique — {date_str}\n\n")
    if not items:
        out.write("Aucune nouvelle correspondance détectée cette semaine.\n")
    else:
        for title, link in items:
            out.write(f"- [{title}]({link})\n")
