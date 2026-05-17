import requests
import os
import json

def translate(word: str) -> str:
    key = os.getenv("API_KEY")
    response = requests.post(f"https://api.apify.com/v2/acts/maged120~google-translate-scraper/runs?token={key}", json={
            "source_lang": "nl",
            "target_lang": "en",
            "text": word
        })
    
    print(response)
    
translate("kat")