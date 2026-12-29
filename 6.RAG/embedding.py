from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY")
)

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="what is python",
    # Optional: shorten vector size (e.g., 512 or 1024) to save storage
    # dimensions=512
)
vectors = response.data[0].embedding
print(vectors)

print(len(vectors))

print(vectors[0])
