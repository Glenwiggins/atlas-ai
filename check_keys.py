from dotenv import load_dotenv
import os

load_dotenv()

key = os.getenv("ALPACA_API_KEY")
secret = os.getenv("ALPACA_SECRET_KEY")

print("KEY:", key[:5] if key else None)
print("SECRET:", secret[:5] if secret else None)