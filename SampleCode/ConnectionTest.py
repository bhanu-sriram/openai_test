
import requests
try:
    response = requests.get("https://api.openai.com/v1/models")
    print("✅ Internet access confirmed.")
except Exception as e:
    print("❌ Internet access failed:", e)
