import os
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from services.retriever import MutualFundRetriever
from services.llm import MutualFundGenService

# Load env from current directory
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)

# Initialize app
app = FastAPI(title="INDmoney Mutual Fund RAG API")

# Add CORS middleware (Phase 6 Improvements)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup services
retriever = MutualFundRetriever()
gen_service = MutualFundGenService()

# API Schema (Phase 6)
class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    answer: str
    source: str
    last_updated: str

@app.post("/chat", response_model=ChatResponse)
async def chat_with_assistant(request: ChatRequest):
    """
    Core RAG orchestrator endpoint.
    Recieves query, retrieves context, and returns formatted LLM response.
    """
    query = request.query
    
    # 1. Retrieve chunks (Phase 7)
    contexts = retriever.retrieve(query, top_k=3)
    
    if not contexts:
        raise HTTPException(status_code=404, detail="No relevant context found in official sources.")
        
    # 2. Get LLM response (Phase 8 + 9 + 10)
    llm_output = gen_service.generate_response(query, contexts)
    
    # Simple parsing to match schema or return raw (LLM already formats as per system prompt)
    # The system prompt ensures citation and 3 sentences.
    # To be strictly compliant with the JSON schema in Phase 6:
    # We could try and extract the bits if we want, but LLM usually does a better job.
    
    return {
        "answer": llm_output,
        "source": contexts[0]['source'],  # Use top context as primary source
        "last_updated": gen_service.last_updated
    }

@app.get("/health")
async def health_check():
    return {"status": "ok", "retriever_active": True}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
