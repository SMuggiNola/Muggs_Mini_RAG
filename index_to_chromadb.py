# ================================================================
# index_to_chromadb.py
# Purpose: Index JSON chunks into ChromaDB for local RAG
# Keep page numbers?
# ================================================================

import json
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

# --- Paths ---
json_path = Path(r"C:\mini-RAG\Chapter1 (1)_chunks.json")
db_path = Path(r"C:\mini-RAG\chroma_db")

# --- Load chunk data ---
with open(json_path, "r", encoding="utf-8") as f:
    chunks = json.load(f)

# --- Set up Chroma client ---
client = chromadb.PersistentClient(path=str(db_path))
collection = client.get_or_create_collection("sociology_chapter1")

# --- Load embedding model (small + fast for local use) ---
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# --- Add chunks to the DB ---
for chunk in chunks:
    collection.add(
        ids=[chunk["id"]],
        documents=[chunk["text"]],
        embeddings=[embedder.encode(chunk["text"]).tolist()],
        metadatas=[{"source": "chapter1"}],
    )

print(f"✅ Indexed {len(chunks)} chunks into ChromaDB at: {db_path}")
