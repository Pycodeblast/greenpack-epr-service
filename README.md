# GreenPack EPR Compliance Service

## Overview

GreenPack EPR Compliance Service is a FastAPI-based backend system built for a fictional plastic packaging producer in India to support Extended Producer Responsibility (EPR) compliance workflows.

The service provides:

1. Monthly declaration submission
2. Reconciliation against ERP procurement records
3. AI-powered question answering over EPR compliance documents using RAG

This project demonstrates API design, enterprise-style integration, LLM usage, deterministic validation, and AI-assisted development workflows.

---

# Features

## Endpoint 1 — POST /declaration

Accepts monthly plastic declarations.

Features:
- Pydantic validation
- UUID generation
- Timestamp generation
- SQLite storage
- Negative quantity validation
- Month format validation

This endpoint intentionally does NOT use an LLM because validation is deterministic.

---

## Endpoint 2 — GET /summary/{producer_id}/{month}

Performs reconciliation between:
- submitted declaration
- mock ERP procurement feed

Features:
- CSV ERP feed integration
- Percentage difference calculation
- >5% discrepancy flagging
- AI-generated narrative summary using Ollama

Deterministic calculations are performed in Python.
The LLM is used only for narrative summarization.

---

## Endpoint 3 — POST /ask

Implements a Retrieval-Augmented Generation (RAG) pipeline over EPR compliance documents.

Features:
- SentenceTransformer embeddings
- FAISS vector search
- Ollama-powered answer generation
- Source citations
- Hallucination guardrails

If the answer is unavailable in the corpus, the system responds:

> "I do not know based on the provided documents."

---

# Tech Stack

| Component | Choice |
|---|---|
| Backend Framework | FastAPI |
| Language | Python |
| Database | SQLite |
| Vector Store | FAISS |
| Embedding Model | all-MiniLM-L6-v2 |
| LLM | Ollama + phi3 |
| ORM / Validation | Pydantic |
| ERP Feed | CSV |
| AI Coding Assistant | Cursor + ChatGPT |

---

# Why These Choices

## FastAPI
Chosen for:
- fast development
- automatic Swagger documentation
- lightweight API architecture

## SQLite
Chosen for simplicity and portability for a small assignment-scale project.

## Ollama + phi3
Chosen because:
- completely local execution
- no paid API dependency
- fast enough for summarization and RAG tasks

## FAISS
Chosen as a lightweight local vector store suitable for small document corpora.

---
🚀 Setup & How to Run
1. Clone the repository
git clone https://github.com/Pycodeblast/greenpack-epr-service.git
cd greenpack-epr-service
2. Create virtual environment
python -m venv venv

Activate:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Run Ollama (LLM service)

Make sure Ollama is installed and model is pulled:
ollama run phi3

5. Start FastAPI server
uvicorn app.main:app --reload

6. Open API Documentation (Swagger UI)
http://127.0.0.1:8000/docs

This opens interactive API testing interface.

🧪 How to Test the System
1. Test Declaration API

Go to:

POST /declaration

Use this JSON:

{
  "producer_id": "GREENPACK-001",
  "month": "2026-04",
  "declared_quantities_kg": {
    "rigid_plastic": 12000,
    "flexible_plastic": 8500,
    "multilayer_plastic": 3200
  }
}

Expected:

Record stored in SQLite
Returns record_id + timestamp

2. Test Reconciliation API

Go to:

GET /summary/GREENPACK-001/2026-04

Expected output:

ERP comparison
% difference calculation
FLAGGED categories (>5%)
AI-generated summary from Ollama

3. Test RAG Q&A API

Go to:

POST /ask

Example input:

{
  "question": "What happens if declarations do not match procurement records?"
}

Expected:

Answer generated from documents
Citations returned

If not found:

"I do not know based on the provided documents."
✅ Verification Checklist

Ensure the system is working correctly:

 /declaration returns record_id
 /summary returns reconciliation + AI summary
 /ask returns grounded answer OR safe fallback
 Swagger UI loads at /docs
 
 Ollama model is running (phi3)
▶ Run Order (Important)
ollama run phi3
uvicorn app.main:app --reload

Then open:

http://127.0.0.1:8000/docs

# Project Structure

```text
greenpack-epr-service/
│
├── app/
│   ├── services/
│   │   ├── reconciliation.py
│   │   ├── llm_service.py
│   │   └── rag_service.py
│   │
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   └── __init__.py
│
├── data/
│   ├── erp_feed.csv
│   └── rag_docs/
│
├── requirements.txt
├── README.md
└── .gitignore


