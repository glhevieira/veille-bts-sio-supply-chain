# Synthèse de veille technologique — BTS SIO (Option SLAM)

## 1. Thématique et problématique
- **Sujet :** La sécurité de la chaîne d'approvisionnement logicielle (*Software Supply Chain Security*) face au *Cyber Resilience Act* (CRA).
- **Problématique :** Comment un développeur ou une équipe SLAM peut-il sécuriser ses dépendances et son pipeline de fabrication logicielle tout en répondant aux exigences de gestion des vulnérabilités et de traçabilité du CRA ?

## 2. Méthodologie et architecture de veille
- **Collecte et traitement :** GitHub Actions (exécution hebdomadaire automatisée), Python (`feedparser`, `urllib`), flux RSS techniques et institutionnels, filtrage par mots-clés, anti-doublons (`seen_links.txt`) et conservation de l'historique (`digest-hebdo.md` et `resume-hebdo.md`).
- **Synthèse IA et contrôle humain :** génération de résumés structurés via l'API Groq avec sélection dynamique d'un modèle actif, suivie d'une relecture critique et de la vérification des sources d'origine pour éviter les approximations.

## 3. Analyse par axes thématiques

### Axe 1 — Menaces sur la chaîne d'approvisionnement et dépendance aux composants tiers
- **Ce que montre la veille :** les projets applicatifs reposent massivement sur des bibliothèques tierces et des outils d'aide au développement ou d'automatisation. Lorsqu'un paquet est compromis ou malveillant, le risque se propage directement au code produit ou aux environnements de build.
- **Articles de référence :**
  - `[Titre de l'article sur les dépendances malveillantes / pare-feu de dépendances]` — [Lien]
  - `[Autre article pertinent de ta veille]` — [Lien]
- **Analyse SLAM & CRA :** en développement applicatif, une dépendance non contrôlée est une porte d'entrée discrète. Le CRA renforce la vigilance sur les composants intégrés aux produits numériques et impose de réagir rapidement lorsqu'une faille est connue.

### Axe 2 — Prévention, détection et remédiation côté développeur
- **Ce que montre la veille :** l'écosystème évolue vers un filtrage plus précoce (avant l'exécution ou l'installation de paquets), des canaux privés de signalement des vulnérabilités pour réduire le temps de réaction, et une aide à la correction (correctifs proposés ou automatisés, vérifiés par les tests).
- **Articles de référence :**
  - `[Titre de l'article sur le signalement privé des vulnérabilités]` — [Lien]
  - `[Titre de l'article sur la remédiation / correction des vulnérabilités]` — [Lien]
- **Analyse SLAM & CRA :** l'automatisation aide à gagner du temps (détection, propositions de mise à jour), mais ne remplace pas la revue de code ni les tests automatisés : un correctif qui casse le build ou introduit une régression reste un risque en production.

### Axe 3 — Cyber Resilience Act (CRA) et gouvernance logicielle
- **Ce que montre la veille :** la sécurité logicielle n'est plus seulement une bonne pratique technique ; elle devient un enjeu réglementaire et organisationnel (suivi des vulnérabilités, délais de prise en compte, transparence sur les composants et maintien en condition de sécurité).
- **Articles de référence :**
  - `[Article ou ressource institutionnelle / analyse CRA]` — [Lien]
- **Analyse SLAM & CRA :** pour un futur développeur SLAM, cela implique de savoir tracer ses dépendances (fichiers de verrouillage, inventaire des composants / SBOM) et de documenter les mises à jour de sécurité.

## 4. Application concrète dans mes projets SLAM
- **Dans mes projets (cours, ateliers, stage) :**
  - Utiliser des fichiers de verrouillage de dépendances (`package-lock.json`, `composer.lock`, `requirements.txt` figés, etc.) plutôt que des versions flottantes non contrôlées.
  - Limiter les dépendances au strict nécessaire et vérifier les mises à jour de sécurité régulièrement.
  - Ne jamais exposer de clés API ou secrets dans le code source (utilisation de variables d'environnement / secrets CI).
  - Garder un esprit critique face aux suggestions générées par IA (code ou résumés de veille) : toujours vérifier et tester.
