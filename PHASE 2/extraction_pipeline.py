import os
import json
import csv
from datetime import datetime

PHASE1_ROOT = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot\PHASE 1"
PHASE2_ROOT = r"c:\Users\Apurva\RAG Chatbot\INDmoney-RAG-Chatbot\PHASE 2"

def consolidate_phase2():
    dataset = []
    
    # 1. INDmoney General Overview
    overview_path = os.path.join(PHASE1_ROOT, "data", "general", "indmoney-mutual-funds-overview.md")
    if os.path.exists(overview_path):
        with open(overview_path, "r", encoding="utf-8") as f:
            content = f.read()
        dataset.append({
            "document_id": "ind_gen_overview",
            "scheme_name": "General",
            "document_type": "platform_overview",
            "text_content": content,
            "source_url": "https://www.indmoney.com/mutual-funds",
            "retrieval_date": "2026-03-14"
        })

    # 2. Scheme Details
    schemes_dir = os.path.join(PHASE1_ROOT, "data", "schemes")
    if os.path.exists(schemes_dir):
        for scheme_folder in os.listdir(schemes_dir):
            file_path = os.path.join(schemes_dir, scheme_folder, "fund-details.md")
            if os.path.exists(file_path):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                dataset.append({
                    "document_id": f"ind_{scheme_folder}",
                    "scheme_name": scheme_folder.replace("-", " ").title(),
                    "document_type": "scheme_details",
                    "text_content": content,
                    "source_url": f"https://www.indmoney.com/mutual-funds/{scheme_folder}",
                    "retrieval_date": "2026-03-14"
                })

    # 3. Factsheet Data (JSON)
    factsheet_path = os.path.join(PHASE1_ROOT, "data", "extracted", "factsheet_data.json")
    if os.path.exists(factsheet_path):
        with open(factsheet_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            for item in data:
                # Get the chunked text as well
                chunk_path = os.path.join(PHASE1_ROOT, "data", "chunks", f"{item['scheme_id']}.txt")
                raw_text = ""
                if os.path.exists(chunk_path):
                    with open(chunk_path, "r", encoding="utf-8") as cf:
                        raw_text = cf.read()
                
                dataset.append({
                    "document_id": f"fact_{item['scheme_id']}",
                    "scheme_name": item['scheme_name'],
                    "document_type": "factsheet",
                    "text_content": raw_text + "\n\nStructured Extraction:\n" + json.dumps(item, indent=2),
                    "source_url": item['source_url'],
                    "retrieval_date": "2026-03-18"
                })

    # 4. Concepts Data (JSON)
    concepts_path = os.path.join(PHASE1_ROOT, "data", "extracted", "concepts_data.json")
    if os.path.exists(concepts_path):
        with open(concepts_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            for item in data:
                dataset.append({
                    "document_id": f"concept_{item['concept']}",
                    "scheme_name": "General",
                    "document_type": "concept_explanation",
                    "text_content": f"Concept: {item['concept']}\nDefinition: {item['definition']}\nKey Points: " + ", ".join(item['key_points']),
                    "source_url": item['source_url'],
                    "retrieval_date": "2026-03-18"
                })

    # Write the output file
    output_file = os.path.join(PHASE2_ROOT, "data", "raw", "raw_extracted_dataset.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=4)
    
    print(f"Phase 2 Output: {len(dataset)} documents extracted to {output_file}")

if __name__ == "__main__":
    consolidate_phase2()
