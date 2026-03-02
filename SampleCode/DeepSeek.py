from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv(override= True)

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=os.environ.get('OPENROUTER_API_KEY',''),
)

completion = client.chat.completions.create(
  extra_headers={
    "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
    "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
  },
  model="deepseek/deepseek-r1-0528:free",
  messages=[
    {
      "role": "user",
      "content": '''Generate product line, processor number, ram, storage, screen size, resolution used in the following string into JSON Format- Yoga Book 9i Intel Core Ultra 7 255H 16GB 512GB SSD Windows 11 Home 14" 2.8K Touch'''
    }
  ]
)

print(completion.choices[0].message.content)
