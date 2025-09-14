from fastapi import FastAPI, Query
from app.indexer import index_documents
from app.search import search_documents

app = FastAPI()

@app.post("/index")
def index_endpoint(path: str):
    files_indexed = index_documents(path)
    return {"status": "indexed", "files": files_indexed}

@app.get("/search")
def search_endpoint(q: str = Query(...)):
    results = search_documents(q)
    return {"results": results}