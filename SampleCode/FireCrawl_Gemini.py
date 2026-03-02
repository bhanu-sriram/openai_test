import requests
import openai  # or use Gemini SDK if preferred

# 🔐 Set your API keys
FIRECRAWL_API_KEY = "your_firecrawl_api_key"
OPENAI_API_KEY = "your_openai_api_key"

# 🌐 Step 1: Crawl a webpage using Firecrawl
def crawl_page(url):
    headers = {
        "Authorization": f"Bearer {FIRECRAWL_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "url": url,
        "options": {
            "extractText": True,
            "extractLinks": False
        }
    }
    response = requests.post("https://api.firecrawl.dev/v1/crawl", json=payload, headers=headers)
    return response.json()

# 🧠 Step 2: Analyze content using OpenAI (or Gemini)
def summarize_content(text):
    openai.api_key = OPENAI_API_KEY
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful summarizer."},
            {"role": "user", "content": f"Summarize the following content:\n\n{text}"}
        ]
    )
    return response['choices'][0]['message']['content']

# 🚀 Step 3: Run the integration
if __name__ == "__main__":
    url = "https://example.com"
    crawl_result = crawl_page(url)
    page_text = crawl_result.get("text", "")

    if page_text:
        summary = summarize_content(page_text[:4000])  # Truncate if needed
        print("🔍 Summary:\n", summary)
    else:
        print("❌ Failed to extract content.")
