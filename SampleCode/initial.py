
import os
from dotenv import load_dotenv
from openai import OpenAI
import httpx

load_dotenv()

# Custom HTTP client with SSL verification disabled
insecure_client = httpx.Client(verify=False, follow_redirects=False)
# print(os.environ.get("OPENAI_API_KEY"))
os.environ.get("GEMINI_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), http_client=insecure_client)

try:
    response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello!"}]
    )
    print("✅ API is working. Response:", response.choices[0].message.content)
except httpx.HTTPStatusError as e:
    print("❌ HTTP error:", e.response.status_code)
    print("🔁 Redirect location:", e.response.headers.get("location"))
except Exception as e:
    print("❌ API call failed:", e)



