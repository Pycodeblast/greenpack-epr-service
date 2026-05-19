from fastapi import FastAPI
from app.schemas import DeclarationRequest
from app.database import conn, cursor
from app.services.reconciliation import reconcile
from app.services.llm_service import generate_summary
from app.services.rag_service import ask_question

import uuid
from datetime import datetime
import json

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "GreenPack EPR Service Running"
    }


# Endpoint 1 - Submit Declaration
@app.post("/declaration")
def create_declaration(data: DeclarationRequest):

    record_id = str(uuid.uuid4())

    created_at = datetime.utcnow().isoformat()

    cursor.execute(
        """
        INSERT INTO declarations
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            record_id,
            data.producer_id,
            data.month,
            json.dumps(data.declared_quantities_kg),
            created_at
        )
    )

    conn.commit()

    return {
        "record_id": record_id,
        "timestamp": created_at,
        "producer_id": data.producer_id,
        "month": data.month,
        "declared_quantities_kg": data.declared_quantities_kg
    }


# Endpoint 2 - Reconciliation Summary
@app.get("/summary/{producer_id}/{month}")
def get_summary(producer_id: str, month: str):

    cursor.execute(
        """
        SELECT declared_quantities
        FROM declarations
        WHERE producer_id = ?
        AND month = ?
        """,
        (producer_id, month)
    )

    row = cursor.fetchone()

    if not row:
        return {
            "error": "Declaration not found"
        }

    declared_quantities = json.loads(row[0])

    reconciliation_results = reconcile(
        declared_quantities,
        producer_id,
        month
    )

    narrative = generate_summary(reconciliation_results)

    result = {
        "producer_id": producer_id,
        "month": month,
        "reconciliation_results": reconciliation_results,
        "narrative_summary": str(narrative)
    }

    print("FINAL RESPONSE:", result)

    return result


# Endpoint 3 - RAG Question Answering
@app.post("/ask")
def ask(data: dict):

    question = data.get("question")

    if not question:
        return {
            "error": "Question is required"
        }

    response = ask_question(question)

    return response