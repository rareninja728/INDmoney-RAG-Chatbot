# Phase 5 — Scheduler (Automated Data Refresh)

## Objective
This phase implements the automated data refresh workflow required for maintaining the accuracy of the Mutual Fund Knowledge Base. It ensures that any updates to HDFC factsheets or regulatory guidelines are periodically reflected in the chatbot.

## 🧱 Architecture Alignment
Covers Phase 12 of the [ARCHITECTURE.md](../ARCHITECTURE.md).

## 📂 Implementation Details
- `scheduler.py`: A background service that orchestrates the data pipeline using `APScheduler`.
- It triggers the **Phase 2** scripts:
  1. `extraction_pipeline.py` (Registry check and fetch)
  2. `cleaning_chunking_pipeline.py` (Text normalization)
  3. `embedding_and_index_pipeline.py` (Embedding generation & Vector DB update)

## ⚙️ Workflow Synchronization
The scheduler ensures a strict sequential execution order:
- **Phase 1 Registry Validation** → **Phase 2 Collection** → **Phase 3 Chunking** → **Phase 4 Embeddings** → **Phase 5 Vector DB Store**.

## 🚀 Usage

### Frequency (Phase 12)
- Current: Weekly refresh (Mondays at 02:00 AM).
- Customizable via `scheduler.py`.

### Start the Scheduler
```powershell
python scheduler.py
```

---
**System Completion Note**: With Phase 5, all 12 phases of the specified architecture have been implemented, providing a complete end-to-end RAG solution for INDmoney Mutual Fund FAQ.
