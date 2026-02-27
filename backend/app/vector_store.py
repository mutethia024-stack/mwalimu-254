import os
import json
import numpy as np
from typing import List, Tuple

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)
INDEX_PATH = os.path.join(DATA_DIR, "vector_index.npy")
META_PATH = os.path.join(DATA_DIR, "metadata.json")


class VectorStore:
    def __init__(self):
        self.index = None
        self.metadata = []
        self.embeddings = []
        self._openai_client = None
        
        # Try to initialize OpenAI client
        try:
            from openai import OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                self._openai_client = OpenAI(api_key=api_key)
                print("Using OpenAI embeddings (text-embedding-3-small)")
            else:
                print("No OPENAI_API_KEY found - using simple retrieval")
        except Exception as e:
            print(f"Could not initialize OpenAI client: {e}")

        if os.path.exists(META_PATH):
            self._load()

    def _load(self):
        with open(META_PATH, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)
        if os.path.exists(INDEX_PATH):
            self.index = np.load(INDEX_PATH)

    def _save(self):
        if self.index is not None:
            np.save(INDEX_PATH, self.index)
        with open(META_PATH, "w", encoding="utf-8") as f:
            json.dump(self.metadata, f, ensure_ascii=False)

    def _embed_texts(self, texts: List[str]) -> np.ndarray:
        if self._openai_client:
            try:
                response = self._openai_client.embeddings.create(
                    model="text-embedding-3-small",
                    input=texts
                )
                embeddings = [item.embedding for item in response.data]
                return np.array(embeddings).astype('float32')
            except Exception as e:
                print(f"OpenAI embedding error: {e}")
        
        # Fallback: simple hash-based embeddings
        import hashlib
        embeddings = []
        for text in texts:
            hash_val = int(hashlib.md5(text.encode()).hexdigest(), 16)
            emb = [(hash_val >> (i * 8)) % 256 / 128.0 - 1.0 for i in range(1536)]
            embeddings.append(emb)
        return np.array(embeddings).astype('float32')

    def build_index(self, docs: List[dict]):
        texts = [d.get("content", "") for d in docs]
        embeddings = self._embed_texts(texts)
        
        self.index = embeddings
        self.metadata = [
            {"id": d.get("id"), "title": d.get("title"), 
             "grade": d.get("grade"), "subject": d.get("subject"), 
             "content": d.get("content")} 
            for d in docs
        ]
        self._save()
        print(f"Built vector index with {len(docs)} documents")

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[dict, float]]:
        if self.index is None or len(self.metadata) == 0:
            return []
        
        q_emb = self._embed_texts([query])
        
        # Cosine similarity
        q_norm = np.linalg.norm(q_emb[0])
        if q_norm == 0:
            return []
        
        emb_norms = np.linalg.norm(self.index, axis=1)
        sims = (self.index @ q_emb[0]) / (emb_norms * q_norm + 1e-12)
        
        top_idxs = np.argsort(sims)[-top_k:][::-1]
        
        results = []
        for idx in top_idxs:
            results.append((self.metadata[int(idx)], float(sims[int(idx)])))
        
        return results


_GLOBAL_STORE = None


def get_store() -> VectorStore:
    global _GLOBAL_STORE
    if _GLOBAL_STORE is None:
        _GLOBAL_STORE = VectorStore()
    return _GLOBAL_STORE
