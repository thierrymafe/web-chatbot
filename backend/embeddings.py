import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed_text(text):
    return client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    ).data[0].embedding

def embed_query(text):
    return embed_text(text)
