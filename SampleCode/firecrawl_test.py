import requests
from dotenv import load_dotenv
import os
from ConnectionTest import response

load_dotenv(override=True)
url='https://api.firecrawl.dev/v1/crawl'
headers={
    "Authorization":f"Bearer {os.environ.get('FIRECRAWL_API_KEY')}",
    "Content-Type":"application/json"
}
payload={
    "url":"https://en.wikipedia.org/wiki/Web_scraping",
    "formats":["markdown","html"],
    "options":{"render":True}

}
fc_response=requests.post(url,headers=headers,json=payload,verify=False)
data=fc_response.json()
print(data.get("data",{}).get("Markdown","no markdown found"))
