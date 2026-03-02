import numpy as np
from sentence_transformers import SentenceTransformer
from retriever import Retriever
from config import settings
from gemini_client import ask_gemini

model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_answer(question):
    retriever = Retriever()

    if not retriever.load():
        return "Please upload and process PDFs first."

    query_vec = model.encode([question])[0]
    docs = retriever.search(query_vec, settings.top_k)

    if not docs:
        return "No relevant information found."

    context = "\n".join([d["text"] for d in docs])

    prompt = f"""
You are a financial assistant.
Extract exact numeric values carefully.

CONTEXT:
{context}

QUESTION:
{question}
"""

    return ask_gemini(prompt)