# very similar to test_embedding.py
# first calculate the embedding of the available contents
# calculate the embedding of the question
# get the similarity score and find the best one
# EXTENSTION STARTS HERE:
# now put the retrieved content to the llm and ask it to respond


# FLOW: Knowledge base -> embedding -> similarity search with question vectors -> retriver -> LLM -> Answer

from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os
from pprint import pprint
from similarity import cosine_similarity

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY")
)


def load_documents():
    documents = {}
    folder = Path(__file__).resolve().parent / "knowledge"
    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text(
            encoding="utf-8"
        )
    return documents

# Step1: calculate all the embeddings of the contents


content_embeddings = {}
documents = load_documents()

for filename, content in documents.items():
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=content,
        # Optional: shorten vector size (e.g., 512 or 1024) to save storage
        dimensions=512
    )
    content_embeddings[filename] = response.data[0].embedding

# pprint(content_embeddings)
# print('-' * 40)

# Step2: calculate embeddings of the question
print("AI >> Enter your question:")
question = input("You >> ")
question_embeddings = {}

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=question,
    # Optional: shorten vector size (e.g., 512 or 1024) to save storage
    dimensions=512
)
question_embeddings[question] = response.data[0].embedding

# pprint(question_embeddings)
# print('-' * 40)

# Step3: calculate cosine similarity with each content against question
similarity_score_index = {}

for filename, content_embed in content_embeddings.items():
    similarity_score_index[filename] = cosine_similarity(
        question_embeddings[question], content_embed)

print("Final scoring:")
pprint(similarity_score_index)
print('-' * 40)

best_key = ''
# Step 4: lets get the best match score
if similarity_score_index:
    best_key, best_score = max(
        similarity_score_index.items(),
        key=lambda item: item[1],
    )
    print(f"Best match: {best_key}")
    print(f"Score: {best_score:.4f}")
else:
    print("No similarity scores to compare.")


# STEP 5: Take user question and LLM calling using context

if best_key != '':
    prompt = f"""
Answer the question using only
the following information.

Context:
{documents[best_key]}

Question:

{question}
"""
    response = client.chat.completions.create(
        model=os.getenv("MODEL") or 'gpt-6-luna',
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    # Display the response
    print(f"AI >> {response.choices[0].message.content}")
else:
    print('Sorry, I do not know the answer.')
