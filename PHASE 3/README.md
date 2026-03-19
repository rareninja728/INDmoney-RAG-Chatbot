# Phase 3 — Backend RAG Service (API Layer)

## Objective
This phase implements the core intelligence layer of the chatbot. It provides a RESTful API that coordinates semantic retrieval from the Phase 2 Knowledge Base and generates factual answers using an LLM.

## 🧱 Architecture Alignment
Covers Phases 6 through 10 of the [ARCHITECTURE.md](../ARCHITECTURE.md):
- **Phase 6**: FastAPI Backend Structure
- **Phase 7**: Retrieval Pipeline (Top-3 semantic chunks)
- **Phase 8**: LLM Integration (Groq / Llama 3)
- **Phase 9**: Safety & Refusal Logic (Advice Filtering)
- **Phase 10**: Citation Enforcement & Response Formatting

## 📂 Implementation Details
- `main.py`: FastAPI server exposing the `/chat` endpoint.
- `services/retriever.py`: Integrates with the FAISS index from Phase 2 to retrieve relevant context.
- `services/llm.py`: Handles the LLM logic, prompting, and safety refusals.
- `.env.template`: Template for the required `GROQ_API_KEY`.

## 🛡️ Safety & Compliance (Phase 9/10)
- **Strictly Factual**: The system prompt enforces responses within the provided context.
- **No Advice**: Requests for investment recommendations are caught by the LLM and diverted to an official AMFI education page.
- **Citation Protocol**: Every successful answer ends with exactly one official source link.
- **Recency Tracking**: Includes a "Last updated from sources" tag (March 2026).

## 🚀 Usage

### 1. Preparation
Copy `.env.template` to `.env` and add your `GROQ_API_KEY`:
```
GROQ_API_KEY=your_key_here
```

### 2. Run the API
```powershell
uvicorn main:app --reload --port 8000
```

### 3. API test
You can test the endpoint using curl:
```bash
curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d '{"query": "What is the exit load for HDFC Large Cap?"}'
```

---
**Next Step**: Proceed to **Phase 4: Frontend Interface** (Streamlit) for end-user interaction.
