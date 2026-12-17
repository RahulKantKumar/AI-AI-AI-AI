from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import GoogleGenerativeAIEmbeddings

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    dimension=64,
)

texts = [
    "Hello this is Rahul kant",
    "Hello your name is Mera Ladka",
    "And you're very beacutiful"
]

# vector = embeddings.embed_query("You are going to learn GenAI")
vector= embeddings.embed_documents(texts)

print(vector)