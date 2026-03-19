# Mutual Fund FAQ Chatbot - Detailed Architecture

## Phase 1 — Corpus Scoping & Source Registry

### Objective
Define the knowledge corpus that the RAG chatbot will use to answer queries.

This phase ensures that the chatbot retrieves information only from trusted public sources.

### Selected AMC
HDFC Mutual Fund

### Selected Schemes
The corpus will contain information for the following schemes:
- HDFC Top 100 Fund (Large Cap)
- HDFC Flexi Cap Fund (Flexi Cap)
- HDFC ELSS Tax Saver Fund (ELSS)
- HDFC Mid-Cap Opportunities Fund (Mid Cap)
- HDFC Balanced Advantage Fund (Hybrid)

### Types of Sources to Collect
Approximately 15–25 pages will be collected.

#### From the AMC website
- Scheme overview pages
- Factsheets
- KIM (Key Information Memorandum)
- SID (Scheme Information Document)
- Scheme FAQs
- Fee/charges pages

#### From regulators
Educational and explanatory pages from:
- Association of Mutual Funds in India
- Securities and Exchange Board of India

Examples:
- Riskometer explanation
- Investor education pages
- Statement download instructions

### Output
A Source Registry File

Example structure:
```
source_id | url | scheme_name | document_type | source_org | last_scraped_date
```

This registry will be used by the data pipeline and scheduler.

## Phase 2 — Data Collection & Extraction

### Objective
Fetch content from all the URLs defined in the source registry.

### Data Types
The system must support two content formats:

#### HTML Pages
Examples:
- scheme pages
- FAQ pages
- help guides

Tools:
- BeautifulSoup
- Playwright (for dynamic pages)

#### PDF Documents
Examples:
- Factsheets
- KIM documents
- SID documents

Tools:
- pdfplumber
- PyPDF

### Information to Extract
The crawler extracts relevant textual sections containing:
- expense ratio
- exit load
- minimum SIP
- lock-in period (ELSS)
- benchmark index
- riskometer
- instructions for downloading statements
- instructions for downloading capital-gains reports

### Output
Raw extracted dataset.

Example structure:
```
document_id | scheme_name | document_type | text_content | source_url | retrieval_date
```

## Phase 3 — Data Cleaning & Chunking

### Objective
Prepare raw documents for semantic retrieval.

### Data Cleaning
Remove irrelevant information such as:
- navigation menus
- website headers/footers
- cookie banners
- repeated disclaimers

Normalize:
- whitespace
- line breaks
- bullet lists
- tables converted to text

### Chunking Strategy
Documents are split into semantic chunks to improve retrieval accuracy.

Typical settings:
- Chunk size: 300–500 tokens
- Chunk overlap: 50 tokens

### Metadata for Each Chunk
Each chunk contains metadata used later during retrieval.
```
chunk_id | scheme_name | document_type | source_url | chunk_text
```

### Output
A clean chunk dataset.

## Phase 4 — Embedding Generation

### Objective
Convert text chunks into numerical vectors that represent semantic meaning.

### Process
Each chunk is passed through an embedding model.
```
chunk_text → embedding_vector
```

Embeddings allow the system to retrieve contextually relevant information, not just keyword matches.

### Output Structure
```
chunk_text | embedding_vector | scheme_name | source_url | document_type
```

## Phase 5 — Vector Database & Indexing

### Objective
Store embeddings in a vector database that supports similarity search.

### Recommended Vector Databases
- FAISS
- Chroma

These databases enable fast nearest-neighbor search.

### Stored Data Structure
Each record contains:
```
embedding_vector | chunk_text | scheme_name | document_type | source_url
```

### Output
A fully indexed vector knowledge base used by the RAG system.

## Phase 6 — Backend RAG Service (API Layer)

### Objective
Provide a backend service that orchestrates the RAG pipeline.

This service receives user queries from the frontend and returns responses.

### Backend Framework
Possible implementations:
- FastAPI
- Flask

### Core Responsibilities
The backend handles:
- user query intake
- query validation
- retrieval pipeline execution
- LLM invocation
- safety checks
- response formatting

### Example API Endpoint
```
POST /chat
```

### Example request
```json
{
 "query": "What is the expense ratio of HDFC Flexi Cap Fund?"
}
```

### Example response
```json
{
 "answer": "...",
 "source": "...",
 "last_updated": "..."
}
```

## Phase 7 — Retrieval Pipeline

### Objective
Retrieve relevant chunks from the vector database.

### Query Processing Steps
```
User Query
↓
Query Embedding
↓
Vector Similarity Search
↓
Top-k Relevant Chunks
```

Typical value: k = 3–5

These chunks provide context for the LLM.

### Output
Relevant chunks containing:
- factual data
- source URLs
- scheme context

## Phase 8 — LLM Integration (Answer Generation)

### Objective
Generate a final response using retrieved context.

The LLM must follow strict constraints defined in the prompt.

### Input to LLM
The prompt includes:
- user query
- retrieved chunks
- response rules

### Response Rules
The LLM must:
- answer facts only
- limit responses to 3 sentences
- include exactly one source link
- avoid investment advice
- avoid performance calculations

### Example Output
```
The expense ratio of HDFC Flexi Cap Fund varies depending on the plan and share class and is disclosed in the official scheme factsheet.

Source: <official link>
Last updated from sources: March 2026
```

## Phase 9 — Safety & Refusal Logic

### Objective
Prevent the chatbot from giving investment advice.

### Detect Advice-Seeking Queries
Examples:
- Should I invest in this fund?
- Which mutual fund is best?
- Should I buy HDFC Flexi Cap Fund?

### Refusal Response
```
I can only provide factual information about mutual fund schemes and cannot offer investment advice.

For investor education, please refer to:
<AMFI education page>
```

Educational references may come from Association of Mutual Funds in India.

## Phase 10 — Response Formatting & Citation Enforcement

### Objective
Ensure all answers follow project constraints.

### Output Format
```
<answer in ≤3 sentences>

Source: <official link>
Last updated from sources: <date>
```

### Citation Rules
- exactly one link
- link must be official
- no multiple citations
- no external blogs

## Phase 11 — Frontend Interface

### Objective
Provide the user interface for interacting with the chatbot.

This interface represents the FAQ assistant for INDmoney.

### Suggested Frontend Tools
- Streamlit (simplest)
- React web interface

### UI Components

#### Chat Input
Users type questions about mutual funds.

#### Example Questions
Displayed on the landing page:
- What is the expense ratio of HDFC Flexi Cap Fund?
- What is the ELSS lock-in period?
- How do I download a capital gains statement?

#### Answer Display
Each response shows:
- chatbot answer
- source citation link
- last updated date

#### Disclaimer
Facts-only. No investment advice.

## Phase 12 — Scheduler (Automated Data Refresh)

### Objective
Ensure that the chatbot uses updated scheme information.

Mutual fund documents such as factsheets may change periodically.

### Scheduler Workflow
The scheduler periodically triggers the data pipeline.
```
Scheduler
↓
Phase 1 Source Validation
↓
Phase 2 Data Collection
↓
Phase 3 Chunking
↓
Phase 4 Embeddings
↓
Phase 5 Vector DB Update
```

### Frequency
Example schedule:
- weekly refresh of factsheets
- monthly document validation

### Implementation Options
- cron jobs
- APScheduler
- Airflow (advanced)

## Final System Flow

### Runtime Query Flow
```
User
↓
Frontend UI
↓
Backend API
↓
Query Embedding
↓
Vector Search
↓
Retrieve Chunks
↓
LLM Answer Generation
↓
Safety Check
↓
Response Formatting
↓
Frontend Display
```

### Background Data Update Flow
```
Scheduler
↓
Source Registry
↓
Data Collection
↓
Data Cleaning
↓
Chunking
↓
Embeddings
↓
Vector DB Update
```

## Technical Implementation Notes

### LLM Integration
- **Primary LLM**: Groq LLM (Llama 3 models) for high-speed inference
- **Fallback LLM**: OpenAI GPT-4 for complex queries
- **Backup LLM**: Anthropic Claude for compliance checking
- **API Management**: Secure Groq API key storage and rotation

### Vector Database
- **Recommended**: Chroma for self-hosted or Pinecone for managed
- **Embedding Model**: OpenAI text-embedding-ada-002
- **Search**: Hybrid (vector + keyword) for optimal retrieval

### Data Sources
- **Primary**: HDFC AMC official website
- **Regulatory**: AMFI and SEBI websites
- **Validation**: Source authenticity verification
- **Updates**: Automated change detection

### Compliance & Governance

#### Response Rules
The chatbot must:
- **Provide facts only** - Strict filtering of any advice or opinion content
- **Keep answers ≤3 sentences** - Automatic truncation for longer responses
- **Include exactly one source link in every answer** - Source validation and verification
- **Refuse advice or opinion queries** (e.g., "Should I invest?") with a polite facts-only message and a relevant educational link
- **Avoid computing or comparing returns** - Instead link to the official factsheet

#### Constraints
- **Use only public sources** - No proprietary or internal data usage
- **Do not collect or store PII** (PAN, Aadhaar, account numbers, OTPs, phone numbers, or emails)
- **Ensure citation transparency** and include: "Last updated from sources: [date]" strictly

#### Data Privacy
- No PII collection or storage
- Secure data handling practices
- Regular privacy audits

#### Regulatory Compliance
- SEBI guidelines adherence
- AMFI code of conduct compliance
- Financial advertising regulations

## Success Metrics
- Query accuracy rate: >95%
- Response time: <2 seconds
- Source coverage: 100% for target schemes
- User satisfaction: >4.5/5

This architecture provides a comprehensive roadmap for building a compliant, accurate, and user-friendly Mutual Fund FAQ chatbot that meets all specified requirements while maintaining regulatory compliance and data privacy standards.
