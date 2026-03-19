import streamlit as st
import requests
import json

# App Configuration
st.set_page_config(
    page_title="INDmoney MF Assistant",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Constants
API_URL = "http://127.0.0.1:8000/chat"

# Custom CSS for the "MF Facts Assistant" UI (ChatGPT style)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif !important;
        background-color: #ffffff !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #f9fafb !important;
        border-right: 1px solid #e5e7eb !important;
    }

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 20px 0;
    }

    .brand-logo {
        background-color: #000000 !important;
        width: 40px;
        height: 40px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 1.2rem;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
    }

    .brand-text {
        color: #111827;
        font-weight: 700;
        font-size: 1.1rem;
        line-height: 1;
    }

    .brand-subtext {
        font-size: 0.75rem;
        color: #6b7280;
        text-transform: uppercase;
    }

    /* Sidebar Content Sections */
    .sb-section {
        background: white;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 20px;
        border: 1px solid #f3f4f6;
    }

    .sb-section-title {
        font-weight: 600;
        font-size: 0.8rem;
        color: #00d09c;
        text-transform: uppercase;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .sb-item {
        font-size: 0.85rem;
        color: #4b5563;
        margin-bottom: 8px;
        display: flex;
        align-items: flex-start;
        gap: 8px;
    }

    /* Force "New Inquiry" Button to Black */
    button[kind="primary"] {
        background-color: #000000 !important;
        border-color: #000000 !important;
        color: white !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    /* Main Content Styling */
    .main-header-container {
        text-align: center;
        margin-top: 60px;
        margin-bottom: 40px;
    }

    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #111827;
        margin-bottom: 12px;
    }

    .main-subtitle {
        color: #6b7280;
        font-size: 1.1rem;
        max-width: 600px;
        margin: 0 auto;
    }

    /* Suggestion Cards */
    .suggestion-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 16px;
        margin: 0 auto;
        max-width: 800px;
        margin-bottom: 40px;
    }

    .suggestion-card {
        background: #fdfdfd;
        border: 1px solid #f1f5f9;
        border-radius: 12px;
        padding: 16px;
        display: flex;
        align-items: center;
        gap: 12px;
        cursor: pointer;
        transition: all 0.2s;
    }

    .suggestion-card:hover {
        border-color: #00d09c;
        background: #f0fdf9;
    }

    .card-icon {
        color: #00d09c;
        background: #f0fdf4;
        width: 36px;
        height: 36px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
    }

    .card-text {
        font-size: 0.9rem;
        color: #374151;
        font-weight: 500;
    }

    /* --- CHAT BUBBLE STYLING --- */
    /* Target Assistant messages specifically for Black Color */
    [data-testid="stChatMessageContent"] p {
        color: #000000 !important; /* Force Pure Black Text */
        font-weight: 400 !important;
        line-height: 1.6 !important;
    }
    
    [data-testid="stChatMessage"] {
        background-color: transparent !important;
        padding: 0.5rem 0 !important;
    }

    /* --- BOTTOM INPUT AREA UI FIX --- */
    /* Target the chat input container to match the light gray rounded style in the screenshot */
    .stChatInput {
        max-width: 800px !important;
        margin: 0 auto !important;
        background: transparent !important;
    }
    
    .stChatInput > div {
        border-radius: 20px !important; /* More rounded as per screenshot */
        border: none !important;
        background-color: #f3f4f6 !important; /* Light gray background */
        padding: 4px 12px !important;
    }
    
    .stChatInput textarea {
        background-color: transparent !important;
        color: #111827 !important;
        font-size: 0.95rem !important;
    }
    
    /* Styling for the circular up arrow send button */
    .stChatInput button {
        background-color: #e5e7eb !important; /* Circle background */
        border-radius: 50% !important;
        border: none !important;
        color: #6b7280 !important; /* Grey arrow */
    }

    /* Disclaimer precisely below input */
    .disclaimer-container {
        position: fixed;
        bottom: 10px;
        left: 50%;
        transform: translateX(-50%);
        width: 100%;
        max-width: 800px;
        text-align: center;
        z-index: 1001;
    }

    .disclaimer {
        font-size: 0.75rem;
        color: #9ba3af;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
    }

    /* Hide standard Streamlit elements */
    header[data-testid="stHeader"] {display: none;}
    footer {visibility: hidden;}

    /* Adjust main column to avoid disclaimer overlap */
    .main .block-container {
        padding-bottom: 100px !important;
        max-width: 800px !important;
        margin: 0 auto !important;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR IMPLEMENTATION ---
with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand">
            <div class="brand-logo">📐</div>
            <div>
                <div class="brand-text">MF Facts</div>
                <div class="brand-subtext">Assistant</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    if st.button("＋ New Inquiry", use_container_width=True, type="primary"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
        <div class="sb-section">
            <div class="sb-section-title">⦿ Bot Capabilities</div>
            <div class="sb-item">• Specific Coverage: Flexi Cap, Small Cap, ELSS funds</div>
            <div class="sb-item">• Fact Retrieval: NAV, Expense Ratio, Lock-in & Exit Load</div>
        </div>
        
        <div class="sb-section" style="border-left: 4px solid #f59e0b;">
            <div class="sb-section-title" style="color: #d97706;">⚠️ Limitations</div>
            <div class="sb-item">• No Investment Advice or personalized recommendations.</div>
            <div class="sb-item">• Historical data only; no future projections.</div>
        </div>

        <div style="margin-top: 30px; font-size: 0.75rem; color: #9ca3af;">
            <b>HELPFUL LINKS</b><br>
            🔗 <a href="https://www.indmoney.com/mutual-funds" target="_blank" style="color: #4b5563; text-decoration: none;">Mutual Fund Explorer</a><br>
            🔗 <a href="https://www.indmoney.com/blog" target="_blank" style="color: #4b5563; text-decoration: none;">Education Blog</a>
        </div>
    """, unsafe_allow_html=True)

# --- MAIN PAGE IMPLEMENTATION ---

# Initialize History
if "messages" not in st.session_state:
    st.session_state.messages = []

# If no messages, show the landing UI
if not st.session_state.messages:
    st.markdown("""
        <div class="main-header-container">
            <div class="main-title">How can I assist you today?</div>
            <div class="main-subtitle">Ask me anything about INDmoney mutual funds — returns, risks, costs & more.</div>
        </div>
        
        <div class="suggestion-grid">
            <div class="suggestion-card">
                <div class="card-icon">🚀</div>
                <div class="card-text">What is the exit load of HDFC Flexi Cap Fund?</div>
            </div>
            <div class="suggestion-card">
                <div class="card-icon">⏳</div>
                <div class="card-text">What is the expense ratio of HDFC Mid Cap Fund?</div>
            </div>
            <div class="suggestion-card">
                <div class="card-icon">📊</div>
                <div class="card-text">What is a Riskometer?</div>
            </div>
            <div class="suggestion-card">
                <div class="card-icon">⚠️</div>
                <div class="card-text">What is the lock-in period of HDFC ELSS Tax Saver Fund?</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
else:
    # Display Chat History 
    # Wrapped in a container to maintain centered narrow layout
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# --- CHAT INPUT AREA ---
prompt = st.chat_input("Message...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        container = st.empty()
        container.markdown("Analyzing fund details...")
        
        try:
            response = requests.post(API_URL, json={"query": prompt}, timeout=60)
            if response.status_code == 200:
                answer = response.json().get("answer", "No data found.")
                # The CSS will ensure this is black and readable
                container.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            else:
                container.error(f"Connectivity error ({response.status_code}).")
        except Exception as e:
            container.error("Assistant is currently syncing data.")

# --- DISCLAIMER (Exactly below the input as per the provided screenshot) ---
st.markdown("""
    <div class="disclaimer-container">
        <div class="disclaimer">
            <span style="background: #e5e7eb; border-radius: 50%; width: 14px; height: 14px; display: inline-flex; align-items: center; justify-content: center; font-size: 10px; color: #6b7280; font-weight: bold;">i</span>
            FACTUAL DATA ASSISTANT. NOT AN INVESTMENT PLATFORM OR ADVISORY SERVICE.
        </div>
    </div>
""", unsafe_allow_html=True)
