
import socket

try:
    ip = socket.gethostbyname("api.openai.com")
    print("✅ DNS resolved: api.openai.com ->", ip)
except Exception as e:
    print("❌ DNS resolution failed:", e)
