# Projet ScaleSERP

Ce projet utilise l'API Scale SERP pour effectuer des recherches Google automatisées et récupérer les résultats au format JSON.

#Fonctionnement
- Le script `scaleserp.py` envoie une requête à l'API Scale SERP avec des paramètres personnalisés (mot-clé, localisation, type d'appareil, etc.).
- La réponse JSON est affichée et sauvegardée dans le fichier `resultats.json`.

#Installation
1. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```
2. Exécutez le script :
   ```
   python scaleserp.py
   ```

## Fichiers
- `scaleserp.py` : script principal pour interroger l'API.
- `resultats.json` : résultats de la recherche Google au format JSON.
- `requirements.txt` : dépendances Python du projet.

## Remarques
- Vous devez renseigner votre propre clé API dans le script.
- L'API permet de personnaliser la recherche (localisation, appareil, nombre de résultats, etc.).

