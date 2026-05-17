import numpy as np
from utils.ai_engine import engine
from openai import OpenAI
import google.generativeai as genai
import os

def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def get_embeddings(texts):
    # Try Gemini first for free tier embeddings
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key:
        try:
            genai.configure(api_key=gemini_key)
            result = genai.embed_content(
                model="models/gemini-embedding-001",
                content=texts,
                task_type="retrieval_document"
            )
            return result['embedding']
        except Exception as e:
            print(f"Gemini embedding error: {e}")
            
    # Fallback to OpenAI
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key:
        client = OpenAI(api_key=openai_key)
        try:
            response = client.embeddings.create(
                input=texts,
                model="text-embedding-ada-002"
            )
            return [data.embedding for data in response.data]
        except Exception as e:
            print(f"OpenAI embedding error: {e}")
            
    return []

def cosine_similarity(a, b):
    # Add small epsilon to avoid division by zero
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return np.dot(a, b) / (norm_a * norm_b)

def retrieve_context(query, document_chunks, document_embeddings, top_k=3):
    if not document_embeddings:
        return ""
    
    query_emb = get_embeddings([query])
    if not query_emb:
        return ""
        
    query_emb = query_emb[0]
    
    similarities = [cosine_similarity(query_emb, doc_emb) for doc_emb in document_embeddings]
    top_indices = np.argsort(similarities)[-top_k:][::-1]
    
    context = "\n\n".join([document_chunks[i] for i in top_indices])
    return context

def generate_rag_response(query, context, model_choice="OpenAI"):
    prompt = f"Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion:\n{query}\n\nAnswer:"
    
    if model_choice == "OpenAI":
        return engine.generate_openai(prompt, system_prompt="You are a helpful assistant answering based on the provided text.")
    elif model_choice == "Claude":
        return engine.generate_claude(prompt, system_prompt="You are a helpful assistant answering based on the provided text.")
    else:
        return engine.generate_gemini(prompt)
