import glob
from app.db import save_embedding
from app.utils import get_embedding

def index_documents(path: str):
    files = glob.glob(f"{path}/**/*.md", recursive=True)
    for file in files:
        with open(file) as f:
            text = f.read()
            emb = get_embedding(text)
            save_embedding(file, text, emb)
    return len(files)