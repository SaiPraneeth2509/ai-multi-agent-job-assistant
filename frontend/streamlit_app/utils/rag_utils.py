import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader

# Use a lightweight embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
_model = None

def get_embedding_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model

def extract_text_from_pdf(pdf_file):
    pdf = PdfReader(pdf_file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text() + "\n"
    return text

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def create_faiss_index(chunks):
    embed_model = get_embedding_model()
    embeddings = embed_model.encode(chunks)
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings, dtype=np.float32))
    return index, embeddings

def search_faiss(index, query, chunks, top_k=3):
    embed_model = get_embedding_model()
    query_vector = embed_model.encode([query])
    distances, indices = index.search(np.array(query_vector, dtype=np.float32), top_k)
    return [chunks[i] for i in indices[0]]
