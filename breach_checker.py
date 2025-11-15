import requests
import os
from dotenv import load_dotenv

load_dotenv()

HIBP_API_KEY = os.getenv("HIBP_API_KEY")
HIBP_URL = "https://haveibeenpwned.com/api/v3/breachedaccount/"

HEADERS = {
    "hibp-api-key": HIBP_API_KEY,
    "user-agent": "EthicalBreachNotifier"
}

def check_breach(email: str):
    url = HIBP_URL + email
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 404:
        return []
    else:
        return None
