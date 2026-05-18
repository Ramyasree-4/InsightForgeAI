from utils.ai_engine import engine
import os
import re
import math

def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def get_embeddings(texts):
    # Lightweight local embeddings using normalized term-frequency vectors.
    # This avoids heavy ML libraries in deployment environments.
    try:
        tokenized = [re.findall(r"\w+", t.lower()) for t in texts]
        vocab = {}
        for doc in tokenized:
            for w in doc:
                if w not in vocab:
                    vocab[w] = len(vocab)

        vectors = []
        for doc in tokenized:
            vec = [0.0] * len(vocab)
            for w in doc:
                vec[vocab[w]] += 1.0
            # L2 normalize
            norm = math.sqrt(sum(x * x for x in vec))
            if norm > 0:
                vec = [x / norm for x in vec]
            vectors.append(vec)
        return vectors
    except Exception as e:
        print(f"Local embedding error: {e}")
        return []

def cosine_similarity(a, b):
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (norm_a * norm_b)

def retrieve_context(query, document_chunks, document_embeddings, top_k=3):
    if not document_embeddings:
        return ""
    
    query_emb = get_embeddings([query])
    if not query_emb:
        return ""
        
    query_emb = query_emb[0]
    
    similarities = [cosine_similarity(query_emb, doc_emb) for doc_emb in document_embeddings]
    top_indices = sorted(range(len(similarities)), key=lambda i: similarities[i], reverse=True)[:top_k]
    
    context = "\n\n".join([document_chunks[i] for i in top_indices])
    return context

def generate_rag_response(query, context, model_choice="Gemini"):
    prompt = f"Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion:\n{query}\n\nAnswer:"
    # Always use Gemini for generation
    return engine.generate_gemini(prompt)
