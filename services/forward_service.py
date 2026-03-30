import requests
from config.settings import FORWARD_URL

def forward_data(payload):
    try:
        response = requests.post(FORWARD_URL, json=payload)
        return response.status_code
    except Exception as e:
        print("Error:", e)
        return None