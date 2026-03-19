import json
import os
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import sys

# Ensure UTF-8 for printing in Windows CMD
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

PHASE2_ROOT = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot\PHASE 2"

def search(query, top_k=3):
    processed_dir = os.path.join(PHASE2_ROOT, "data", "processed")
    index = faiss.read_index(os.path.join(processed_dir, "vector_kb.index"))
    
    with open(os.path.join(processed_dir, "vector_metadata.json"), "r", encoding="utf-8") as f:
        metadata = json.load(f)

    model = SentenceTransformer('all-MiniLM-L6-v2')
    query_vector = model.encode([query]).astype('float32')
    
    distances, indices = index.search(query_vector, top_k)
    
    results = []
    for i, idx in enumerate(indices[0]):
        if idx < len(metadata):
            results.append({
                "score": float(distances[0][i]),
                "content": metadata[idx]
            })
    return results

if __name__ == "__main__":
    test_queries = [
        "What is the expense ratio of HDFC Flexi Cap?",
        "Explain ELSS lock-in period",
        "What is the riskometer?"
    ]
    
    for q in test_queries:
        print(f"\nQuery: {q}")
        res = search(q)
        for r in res:
            try:
                print(f"- [{r['content']['scheme_name']}] {r['content']['chunk_text'][:100]}...")
            except:
                # Fallback for weird characters if stdout reconfigure failed
                print(f"- [{r['content']['scheme_name']}] {r['content']['chunk_text'][:100].encode('ascii', errors='replace').decode()}...")
