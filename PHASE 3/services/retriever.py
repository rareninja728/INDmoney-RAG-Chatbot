import json
import os
import faiss
import numpy as np
import sys
from sentence_transformers import SentenceTransformer

# Standardize path for indexing
PHASE2_DATA = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot\PHASE 2\data\processed"

class MutualFundRetriever:
    def __init__(self, data_dir=PHASE2_DATA):
        self.index_path = os.path.join(data_dir, "vector_kb.index")
        self.meta_path = os.path.join(data_dir, "vector_metadata.json")
        
        # Load FAISS index
        self.index = faiss.read_index(self.index_path)
        
        # Load metadata
        with open(self.meta_path, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)
            
        # Load embedding model
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
    def retrieve(self, query, top_k=4):
        # Convert query to vector
        query_vector = self.model.encode([query]).astype('float32')
        
        # Search index
        distances, indices = self.index.search(query_vector, top_k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata):
                results.append({
                    "score": float(distances[0][i]),
                    "text": self.metadata[idx]['chunk_text'],
                    "source": self.metadata[idx]['source_url'],
                    "scheme": self.metadata[idx]['scheme_name'],
                    "type": self.metadata[idx]['document_type']
                })
        return results

if __name__ == "__main__":
    # Internal test
    retriever = MutualFundRetriever()
    test_res = retriever.retrieve("HDFC Flexi Cap expense ratio")
    for r in test_res:
        print(f"[{r['scheme']}] {r['text'][:50]}... | {r['source']}")
