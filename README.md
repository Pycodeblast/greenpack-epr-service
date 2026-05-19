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