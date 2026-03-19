# 💸 INDmoney Mutual Fund Assistant (RAG FAQ)

A highly polished, AI-powered FAQ assistant for INDmoney Mutual Funds. This application uses a **RAG (Retrieval-Augmented Generation)** pipeline to provide factual, citation-backed answers about HDFC Flexi Cap, Mid Cap, and ELSS funds directly from official factsheets and regulatory data.

---

## 🚀 Key Features

*   **Premium UI/UX**: Centered, clean "ChatGPT-style" landing page with a persistent sidebar.
*   **Factual Accuracy**: Powered by **Llama 3.3 (70B) via Groq Cloud**, strictly grounded in the local FAISS vector knowledge base.
*   **Specific Coverage**: Detailed information on Flexi Cap, Small Cap, and ELSS Tax Saver funds (Expense Ratios, Exit Loads, Lock-in periods, etc.).
*   **Citation Engine**: Every answer includes a direct source link to the official fund documentation.
*   **Safe Retrieval**: Refuses to provide personalized investment advice, adhering to SEBI/INDmoney safety standards.

---

## 🛠️ Technology Stack

*   **Frontend**: Streamlit (Premium Custom CSS)
*   **LLM**: Groq Cloud (Llama-3.3-70b-versatile)
*   **Vector DB**: FAISS (Facebook AI Similarity Search)
*   **Embeddings**: `all-MiniLM-L6-v2` (Sentence Transformers)
*   **Source Data**: April 2026 Mutual Fund Factsheets

---

## 📦 Deployment Ready (Streamlit Cloud)

This repository is optimized for one-click deployment on **Streamlit Cloud**.

### 1. Add your API Key
After deploying the repo to Streamlit Cloud, go to **Settings > Secrets** and add:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

### 2. Main Entry Point
The application entry point is **`app.py`**.

---

## 🖥️ Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/rareninja728/INDmoney-RAG-Chatbot.git
   cd INDmoney-RAG-Chatbot
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Environment Variable**:
   Create a `.env` file or export your key:
   ```bash
   # On Windows
   $env:GROQ_API_KEY="your_key"
   ```

4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

---

## 🧭 How it Works

1.  **Ingestion**: Fund factsheets are chunked and converted into semantic vectors using Sentence Transformers.
2.  **Indexing**: Vectors are stored in a FAISS index for high-speed similarity search.
3.  **Retrieval**: When you ask a question, the most relevant fund data is retrieved.
4.  **Generation**: The LLM synthesizes a 1-3 sentence answer using ONLY the retrieved facts.
5.  **Output**: You get a high-quality, cited response in a black-on-white high-contrast theme.

---

*ℹ️ Factual data assistant. Not an investment platform or advisory service.*
