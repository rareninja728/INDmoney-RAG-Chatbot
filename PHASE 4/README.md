# Phase 4 — Frontend Interface (Streamlit)

## Objective
This phase provides the interactive user interface for the INDmoney Mutual Fund Assistant. It allows users to query the RAG system while maintaining a clean, professional, and compliant user experience.

## 🧱 Architecture Alignment
Covers Phase 11 of the [ARCHITECTURE.md](../ARCHITECTURE.md).

## 📂 Implementation Details
- `app.py`: Streamlit application serving as the frontend.
- Sidebar integration with common user queries for easy access.
- Professional styling with custom CSS following web design guidelines.
- Dynamic error handling for backend availability.

## ⚙️ Features
- **Semantic Chat**: Natural language interface for mutual fund queries.
- **Example Library**: Quick-access buttons for standard FAQs (Phase 11).
- **Compliance Display**: Clear visibility of source citations and last updated timestamps.
- **Mandatory Disclaimer**: Refusal of investment advice enforced both at the UI and LLM level (Phase 9/11).

## 🚀 Usage

### 1. Ensure Backend is Running (Phase 3)
```powershell
uvicorn main:app --reload --port 8000
```

### 2. Start the Frontend
```powershell
streamlit run app.py
```

---
**Deployment Note**: For local development, ensure the backend API URL is reachable from the frontend's environment.
