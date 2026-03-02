import faiss
import pickle
import numpy as np
from config import settings

class Retriever:
    def __init__(self):
        self.index = None
        self.meta = None

    def load(self):
        if not settings.faiss_index_path.exists():
            return False

        try:
            self.index = faiss.read_index(str(settings.faiss_index_path))

            with open(settings.faiss_meta_path, "rb") as f:
                self.meta = pickle.load(f)

            return True

        except Exception:
            print("FAISS index corrupted.")
            self.index = None
            self.meta = None
            return False

    def search(self, query_vec, top_k):
        if self.index is None:
            return []

        query_vec = np.array(query_vec).astype("float32").reshape(1, -1)
        _, indices = self.index.search(query_vec, top_k)

        return [self.meta[i] for i in indices[0] if i != -1]