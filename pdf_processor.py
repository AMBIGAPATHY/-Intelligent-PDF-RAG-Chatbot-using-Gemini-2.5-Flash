import faiss
import pickle
import numpy as np
import pdfplumber
from sentence_transformers import SentenceTransformer
from config import settings

model = SentenceTransformer("all-MiniLM-L6-v2")

CHUNK_SIZE = 800
CHUNK_OVERLAP = 200

def clean_text(text):
    return text.replace("\n", " ").strip()

def chunk_text(text):
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks

def extract_text_from_pdf(file):
    full_text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            full_text += page.extract_text() or ""
    return clean_text(full_text)

def build_faiss_from_pdfs(uploaded_files):
    documents = []
    all_chunks = []

    for file in uploaded_files:
        text = extract_text_from_pdf(file)
        chunks = chunk_text(text)

        for chunk in chunks:
            documents.append({"text": chunk})
            all_chunks.append(chunk)

    if not all_chunks:
        return

    embeddings = model.encode(all_chunks)
    embeddings = np.array(embeddings).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, str(settings.faiss_index_path))

    with open(settings.faiss_meta_path, "wb") as f:
        pickle.dump(documents, f)