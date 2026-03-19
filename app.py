import streamlit as st
import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

# --- DEPLOYMENT CONFIGURATION ---
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
INDEX_PATH = os.path.join(DATA_DIR, "vector_kb.index")
META_PATH = os.path.join(DATA_DIR, "vector_metadata.json")

# App Configuration
st.set_page_config(
    page_title="INDmoney MF Assistant",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- BACKEND LOGIC (CONSOLIDATED) ---

@st.cache_resource
def load_resources():
    """Load FAISS index, metadata, and embedding model once."""
    index = faiss.read_index(INDEX_PATH)
    with open(META_PATH, "r", encoding="utf-8") as f:
        metadata = json.load(f)
    model = SentenceTransformer('all-MiniLM-L6-v2')
    return index, metadata, model

class UnifiedRAGEngine:
    def __init__(self):
        self.index, self.metadata, self.model = load_resources()
        # On Streamlit Cloud, set GROQ_API_KEY in Secrets
        self.api_key = st.secrets.get("GROQ_API_KEY") if "GROQ_API_KEY" in st.secrets else os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=self.api_key) if self.api_key else None
        self.last_updated = "March 2026"
        self.refusal_link = "https://www.amfiindia.com/investor-education"

    def retrieve(self, query, top_k=4):
        query_vector = self.model.encode([query]).astype('float32')
        distances, indices = self.index.search(query_vector, top_k)
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata):
                results.append({
                    "text": self.metadata[idx]['chunk_text'],
                    "source": self.metadata[idx]['source_url'],
                    "scheme": self.metadata[idx]['scheme_name']
                })
        return results

    def generate(self, query):
        if not self.client:
            return "⚠️ Groq API key is missing. Please add it to Streamlit Secrets."
        
        contexts = self.retrieve(query)
        context_text = "\n\n".join([f"Source: {c['source']}\nContent: {c['text']}" for c in contexts])
        
        system_prompt = f"""
        You are a factual Mutual Fund FAQ Assistant for INDmoney.
        Rule 1: Answer using the provided context ONLY. If not found, say you don't know based on official sources.
        Rule 2: Limit your answer to exactly 1 to 3 sentences.
        Rule 3: You MUST NOT provide investment advice or opinions.
        Rule 4: Always include EXACTLY ONE source link from the provided context at the end.
        Rule 5: Citation format: Source: <URL>
        Last updated from sources: {self.last_updated}
        
        If advice is asked, explain you only provide facts and point here: {self.refusal_link}
        """

        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Context:\n{context_text}\n\nQuery: {query}"}
                ],
                temperature=0.1,
                max_tokens=250
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Service currently syncing: {str(e)}"

# Initialize Engine
engine = UnifiedRAGEngine()

# --- PREMIUM UI STYLING ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [data-testid="stAppViewContainer"] { font-family: 'Inter', sans-serif !important; background-color: #ffffff !important; }

    /* Sidebar - Black Branding */
    section[data-testid="stSidebar"] { background-color: #f9fafb !important; border-right: 1px solid #e5e7eb !important; }
    .brand-logo { background-color: #000000 !important; width: 40px; height: 40px; border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; font-size: 1.2rem; }
    button[kind="primary"] { background-color: #000000 !important; border-color: #000000 !important; color: white !important; border-radius: 8px !important; font-weight: 600 !important; }

    /* Main Branding */
    .sb-section-title { font-weight: 600; font-size: 0.8rem; color: #00d09c; text-transform: uppercase; margin-bottom: 12px; }
    .main-header-container { text-align: center; margin-top: 50px; }
    .main-title { font-size: 2.5rem; font-weight: 800; color: #111827; }

    /* Suggestion Grid */
    .suggestion-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; max-width: 800px; margin: 40px auto; }
    .suggestion-card { background: #fdfdfd; border: 1px solid #f1f5f9; border-radius: 12px; padding: 16px; display: flex; align-items: center; gap: 12px; }
    .card-icon { color: #00d09c; background: #f0fdf4; width: 36px; height: 36px; border-radius: 8px; display: flex; align-items: center; justify-content: center; }

    /* Chat Styling */
    [data-testid="stChatMessageContent"] p { color: #000000 !important; line-height: 1.6 !important; }

    /* Bottom Part Fix (Light Gray Rounded Input) */
    .stChatInput { max-width: 800px !important; margin: 0 auto !important; }
    .stChatInput > div { border-radius: 20px !important; border: none !important; background-color: #f3f4f6 !important; padding: 4px 12px !important; }
    .stChatInput button { background-color: #e5e7eb !important; border-radius: 50% !important; }

    /* Centered Disclaimer below input */
    .disclaimer-container { position: fixed; bottom: 10px; left: 50%; transform: translateX(-50%); width: 100%; max-width: 800px; text-align: center; }
    .disclaimer { font-size: 0.75rem; color: #9ba3af; text-transform: uppercase; display: flex; align-items: center; justify-content: center; gap: 6px; }

    header[data-testid="stHeader"] {display: none;}
    footer {visibility: hidden;}
    .main .block-container { padding-bottom: 100px !important; max-width: 800px !important; margin: 0 auto !important; }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("""
        <div style="display: flex; align-items: center; gap: 12px; padding: 20px 0;">
            <div class="brand-logo">📐</div>
            <div>
                <div style="color: #111827; font-weight: 700; font-size: 1.1rem;">MF Facts</div>
                <div style="font-size: 0.75rem; color: #6b7280; text-transform: uppercase;">Assistant</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    if st.button("＋ New Inquiry", use_container_width=True, type="primary"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
        <div style="background: white; border-radius: 12px; padding: 16px; margin-bottom: 20px; border: 1px solid #f3f4f6;">
            <div class="sb-section-title">⦿ Bot Capabilities</div>
            <div style="font-size: 0.85rem; color: #4b5563; margin-bottom: 8px;">• Specific Coverage: Flexi Cap, Small Cap, ELSS funds</div>
            <div style="font-size: 0.85rem; color: #4b5563;">• Fact Retrieval: NAV, Expense Ratio, Lock-in & Exit Load</div>
        </div>
        <div style="margin-top: 30px; font-size: 0.75rem; color: #9ca3af;">
            <b>HELPFUL LINKS</b><br>
            🔗 <a href="https://www.indmoney.com/mutual-funds" target="_blank" style="color: #4b5563; text-decoration: none;">Mutual Fund Explorer</a><br>
            🔗 <a href="https://www.indmoney.com/blog" target="_blank" style="color: #4b5563; text-decoration: none;">Education Blog</a>
        </div>
    """, unsafe_allow_html=True)

# --- MAIN PAGE ---
if "messages" not in st.session_state: st.session_state.messages = []

if not st.session_state.messages:
    st.markdown("""
        <div class="main-header-container">
            <div class="main-title">How can I assist you today?</div>
            <div style="color: #6b7280; font-size: 1.1rem; margin-top: 12px;">Ask me anything about INDmoney mutual funds — returns, risks, costs & more.</div>
        </div>
        <div class="suggestion-grid">
            <div class="suggestion-card"><div class="card-icon">🚀</div><div>What is the exit load of HDFC Flexi Cap Fund?</div></div>
            <div class="suggestion-card"><div class="card-icon">⏳</div><div>What is the expense ratio of HDFC Mid Cap Fund?</div></div>
            <div class="suggestion-card"><div class="card-icon">📊</div><div>What is a Riskometer?</div></div>
            <div class="suggestion-card"><div class="card-icon">⚠️</div><div>What is the lock-in period of HDFC ELSS Tax Saver Fund?</div></div>
        </div>
    """, unsafe_allow_html=True)
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]): st.markdown(msg["content"])

if prompt := st.chat_input("Message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"): st.markdown(prompt)
    with st.chat_message("assistant"):
        container = st.empty()
        container.markdown("Analyzing fund details...")
        answer = engine.generate(prompt)
        container.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})

st.markdown("""
    <div class="disclaimer-container">
        <div class="disclaimer">
            <span style="background: #e5e7eb; border-radius: 50%; width: 14px; height: 14px; display: inline-flex; align-items: center; justify-content: center; font-size: 10px; color: #6b7280; font-weight: bold;">i</span>
            FACTUAL DATA ASSISTANT. NOT AN INVESTMENT PLATFORM OR ADVISORY SERVICE.
        </div>
    </div>
""", unsafe_allow_html=True)
