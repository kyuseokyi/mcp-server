from app.db import get_all_embeddings
from app.utils import get_embedding
import numpy as np

def search_documents(query: str, top_k: int = 3):
    q_emb = get_embedding(query)
    docs = get_all_embeddings()
    results = []
    for doc in docs:
        sim = np.dot(q_emb, doc['embedding']) / (np.linalg.norm(q_emb) * np.linalg.norm(doc['embedding']))
        results.append({"file": doc['file'], "text": doc['text'][:200], "score": float(sim)})
    results.sort(key=lambda x: x['score'], reverse=True)
    return results[:top_k]