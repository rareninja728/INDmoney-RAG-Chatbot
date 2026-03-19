import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

PHASE2_ROOT = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot\PHASE 2"

def setup_vector_db():
    input_file = os.path.join(PHASE2_ROOT, "data", "processed", "processed_chunks.json")
    if not os.path.exists(input_file):
        print("Processed chunks not found.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    print(f"Loading model and encoding {len(chunks)} chunks...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Extract texts and generate embeddings
    texts = [c['chunk_text'] for c in chunks]
    embeddings = model.encode(texts, show_progress_bar=True)
    embeddings = np.array(embeddings).astype('float32')

    # Create FAISS index (Phase 5)
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    # Save Phase 4 Output: Raw embeddings with metadata
    embedded_data = []
    for i, chunk in enumerate(chunks):
        embedded_data.append({
            "chunk_text": chunk['chunk_text'],
            "scheme_name": chunk['scheme_name'],
            "source_url": chunk['source_url'],
            "document_type": chunk['document_type'],
            # Note: We omit the vector from JSON to save space, it's in the FAISS index
        })

    # Save Files
    output_dir = os.path.join(PHASE2_ROOT, "data", "processed")
    
    # Save mapping the index metadata
    with open(os.path.join(output_dir, "vector_metadata.json"), "w", encoding="utf-8") as f:
        json.dump(embedded_data, f, indent=4)
    
    # Save the FAISS index
    faiss.write_index(index, os.path.join(output_dir, "vector_kb.index"))

    print(f"Phase 4 & 5 Complete. Vector database created at {output_dir}")

if __name__ == "__main__":
    setup_vector_db()
