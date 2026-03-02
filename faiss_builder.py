import faiss
import pickle
import numpy as np
from config import settings

def build_sample_index():
    print("Building new FAISS index...")

    documents = [
        {"text": "Gemini is Google's LLM.", "source": "doc1"},
        {"text": "FAISS is used for vector similarity search.", "source": "doc2"},
        {"text": "Streamlit builds ML web apps easily.", "source": "doc3"},
    ]

    dim = 384
    vectors = []

    for doc in documents:
        vec = np.random.rand(dim).astype("float32")
        vec = vec / np.linalg.norm(vec)
        vectors.append(vec)

    vectors = np.array(vectors)

    index = faiss.IndexFlatL2(dim)
    index.add(vectors)

    faiss.write_index(index, str(settings.faiss_index_path))

    with open(settings.faiss_meta_path, "wb") as f:
        pickle.dump(documents, f)

    print("FAISS index built successfully.")