import sqlite3
import pickle

conn = sqlite3.connect("mcp.db", check_same_thread=False)

def save_embedding(file, text, embedding):
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS docs (file TEXT, text TEXT, embedding BLOB)"
    )
    cur.execute(
        "INSERT INTO docs (file, text, embedding) VALUES (?, ?, ?)",
        (file, text, pickle.dumps(embedding)),
    )
    conn.commit()

def get_all_embeddings():
    cur = conn.cursor()
    cur.execute("SELECT file, text, embedding FROM docs")
    rows = cur.fetchall()
    docs = []
    for file, text, emb_blob in rows:
        docs.append({"file": file, "text": text, "embedding": pickle.loads(emb_blob)})
    return docs