import json
import os
import re
from langchain_text_splitters import RecursiveCharacterTextSplitter

PHASE2_ROOT = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot\PHASE 2"

def clean_text(text):
    # Remove excessive newlines
    text = re.sub(r'\n{3,}', '\n\n', text)
    # Remove leading/trailing whitespace
    text = text.strip()
    return text

def process_chunks():
    raw_dataset_path = os.path.join(PHASE2_ROOT, "data", "raw", "raw_extracted_dataset.json")
    if not os.path.exists(raw_dataset_path):
        print("Raw dataset not found.")
        return

    with open(raw_dataset_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    # Note: 500 characters is a safe approximation for tokens if not using tiktoken directly in the splitter.
    # However, RecursiveCharacterTextSplitter can be told to count by tokens if desired.
    # We will use RecursiveCharacterTextSplitter with chunk_size=500, overlap=50
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
        is_separator_regex=False,
    )

    chunked_dataset = []
    chunk_counter = 0

    for doc in raw_data:
        cleaned_content = clean_text(doc['text_content'])
        chunks = text_splitter.split_text(cleaned_content)
        
        for chunk in chunks:
            chunk_counter += 1
            chunked_dataset.append({
                "chunk_id": f"chunk_{chunk_counter:04d}",
                "scheme_name": doc['scheme_name'],
                "document_type": doc['document_type'],
                "source_url": doc['source_url'],
                "chunk_text": chunk
            })

    output_file = os.path.join(PHASE2_ROOT, "data", "processed", "processed_chunks.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(chunked_dataset, f, indent=4)

    print(f"Phase 3 Output: {len(chunked_dataset)} chunks created to {output_file}")

if __name__ == "__main__":
    process_chunks()
