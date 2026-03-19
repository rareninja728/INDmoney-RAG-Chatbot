# Phase 2 — Data Processing & Knowledge Base Construction

## Objective
This phase transforms the raw extracted data from Phase 1 into a searchable, semantically aware Knowledge Base (KB). It implements the core data pipeline required for the RAG (Retrieval-Augmented Generation) chatbot for INDmoney.

## 🧱 Architecture Alignment
This implementation covers the first 5 phases of the core [ARCHITECTURE.md](../ARCHITECTURE.md):
- **Phase 1**: Source Registry Establishment
- **Phase 2**: Data Consolidation & Extraction
- **Phase 3**: Data Cleaning & Semantic Chunking
- **Phase 4**: Embedding Generation (Vectorization)
- **Phase 5**: Vector Database & Indexing (FAISS)

## 📂 Directory Structure
- `metadata/source_registry.csv`: Formal register of all 15+ official sources (INDmoney, HDFC MF, AMFI, SEBI).
- `data/raw/raw_extracted_dataset.json`: Unified dataset of all text and structured extractions.
- `data/processed/processed_chunks.json`: Cleaned and chunked text ready for indexing.
- `data/processed/vector_kb.index`: High-performance **FAISS Vector Database**.
- `data/processed/vector_metadata.json`: Chunk-to-metadata mapping for search retrieval.

## 🛠️ Execution Pipeline
We have established a modular pipeline consisting of 3 core scripts:

1.  **`extraction_pipeline.py`**: 
    - Consolidates all data from Phase 1 (Markdown fund details, JSON factsheets, SEBI/AMFI concepts).
    - Maps each document to its source ID and URL for traceability.
2.  **`cleaning_chunking_pipeline.py`**:
    - Normalizes whitespace and removes redundant formatting.
    - Uses a `RecursiveCharacterTextSplitter` with a chunk size of **500 characters** and **50 character overlap** to maintain semantic context.
3.  **`embedding_and_index_pipeline.py`**:
    - Uses the `all-MiniLM-L6-v2` SentenceTransformer model (384-dimensional vectors).
    - Generates embeddings for all 148+ chunks.
    - Builds a FAISS (Facebook AI Similarity Search) index for sub-millisecond similarity lookups.

## ⚙️ Technical Specifications
- **Embedding Model**: `all-MiniLM-L6-v2` (SentenceTransformers)
- **Vector Index**: `faiss-cpu` (L2 Distance search)
- **Chunking Strategy**: Recursive Character Splitting (300-500 Tokens equivalent)
- **Traceability**: Every chunk preserves its `source_url`, `scheme_name`, and `document_type`.

## ✅ Verification
You can verify the Knowledge Base performance by running:
```powershell
python "PHASE 2/test_retrieval.py"
```
Test results demonstrate high accuracy in retrieving both **fund-specific facts** (e.g., Expense Ratios) and **educational concepts** (e.g., ELSS Lock-in details).

---
**Next Step**: Proceed to **Phase 6: Backend RAG Service** to expose these capabilities via an API.
