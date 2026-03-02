
import requests

try:
    response = requests.get("https://142.250.206.42", timeout=10, verify=False)
    print("Status Code:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Connection failed:", e)
