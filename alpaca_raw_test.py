from dotenv import load_dotenv
import os
import requests

# Load .env file
load_dotenv()

# Get Alpaca keys from .env
KEY = os.getenv("ALPACA_API_KEY")
SECRET = os.getenv("ALPACA_SECRET_KEY")

# Check that keys loaded (does not reveal them)
print("Key loaded:", KEY[:5] if KEY else "MISSING")
print("Secret loaded:", SECRET[:5] if SECRET else "MISSING")

url = "https://paper-api.alpaca.markets/v2/account"

headers = {
    "APCA-API-KEY-ID": KEY,
    "APCA-API-SECRET-KEY": SECRET
}

response = requests.get(
    url,
    headers=headers
)

print("Status:", response.status_code)
print(response.text)