# Test Scraping & API Scale SERP

Ce dossier contient deux projets indépendants pour tester des techniques de scraping et l'utilisation de Scale SERP :

#1. hackernews
Scraping du site Hacker News avec Scrapy pour extraire les titres, sources et upvotes des articles. Les résultats sont enregistrés dans un fichier CSV.

- Voir `hackernews/README.md` pour les détails et la procédure.

#2. scaleSERP
Interrogation de l'API Scale SERP pour récupérer des résultats Google au format JSON. Le script enregistre la réponse dans `resultats.json`.

- Voir `scaleSERP/README.md` pour les détails et la procédure.

## Objectif du test
Comparer deux approches :
- Scraping direct d'un site web avec Scrapy
- Utilisation d'une API tierce pour obtenir des résultats structurés

Chaque projet est autonome et documenté dans son propre dossier.
