

import requests
import json
import os
from dotenv import load_dotenv

# Charger les variables d'environnement depuis .env
load_dotenv()
API_KEY = os.getenv('API_KEY')

params = {
    'api_key': API_KEY,
    'q': "domino's pizza",
    'location': 'Paris,Paris,Ile-de-France,France',
    'device': 'mobile',
    'page': 1,
    'num': 20
}

api_result = requests.get('https://api.scaleserp.com/search', params)

print(json.dumps(api_result.json(), ensure_ascii=False, indent=2))

with open('resultats.json', 'w', encoding='utf-8') as f:
    json.dump(api_result.json(), f, ensure_ascii=False, indent=2)
