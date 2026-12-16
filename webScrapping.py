import os
from pathlib import Path

from bs4 import BeautifulSoup
from dotenv import load_dotenv
import requests
from google import genai

load_dotenv(Path(__file__).resolve().parent / ".env")

url = "https://en.wikipedia.org/wiki/Adolf_Hitler"

# 1. Add headers so Wikipedia knows who is requesting (good scraping practice)
headers = {
    "User-Agent": (
        "MyPythonLearningBot/1.0"
        "(https://github.com/your-username/your-repo; your_email@example.com)"
    )
}

# 2. Fetch the actual HTML content from the web using requests
response = requests.get(url, headers=headers)

# 3. Pass the fetched HTML text into BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Example: Print the title of the article
print("Page Title:", soup.title.text)

# Example: Extract main paragraph text for summarization
paragraphs = soup.find_all("p")
text_content = " ".join([p.text for p in paragraphs[:2]])  # First 5 paragraphs
# print("Sample Content Extracted:", text_content[:500], "...")


client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=f"Summarise this text and give me summary in one liner bullet points: {text_content}"
    )

print(interaction.output_text)

