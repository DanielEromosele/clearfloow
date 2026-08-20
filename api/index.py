from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import hashlib
import time

app = FastAPI(
    title="ClearFlow Verification API",
    description="Zero-Knowledge Document & Credential Verification Engine",
    version="1.0.0"
)

MOCK_LEDGER = {
    "8f9a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a": {
        "doc_type": "Academic Certificate",
        "issue_date": "August 2026",
        "is_active": True
    },
    "1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b": {
        "doc_type": "Institutional Fee Receipt",
        "issue_date": "July 2026",
        "is_active": True
    }
}

class VerificationRequest(BaseModel):
    document_payload: str
    visual_layout_score: float
    verifier_id: str

class VerificationResponse(BaseModel):
    status: str
    composite_confidence_score: float
    doc_type: Optional[str] = None
    issue_date: Optional[str] = None
    audit_hash: str

@app.post("/api/verify", response_model=VerificationResponse)
def verify_document(request: VerificationRequest):
    doc_hash = hashlib.sha256(request.document_payload.encode()).hexdigest()
    ledger_entry = MOCK_LEDGER.get(doc_hash)
    db_score = 100.0 if (ledger_entry and ledger_entry["is_active"]) else 0.0
    
    composite_score = round((0.5 * request.visual_layout_score) + (0.5 * db_score), 2)
    
    if composite_score >= 85.0:
        status_result = "VERIFIED"
    elif composite_score >= 50.0:
        status_result = "FLAGGED FOR REVIEW"
    else:
        status_result = "REJECTED / UNVERIFIED"

    audit_raw = f"{time.time()}:{request.verifier_id}:{doc_hash}:{status_result}"
    audit_hash = hashlib.sha256(audit_raw.encode()).hexdigest()

    return VerificationResponse(
        status=status_result,
        composite_confidence_score=composite_score,
        doc_type=ledger_entry["doc_type"] if ledger_entry else "Unknown",
        issue_date=ledger_entry["issue_date"] if ledger_entry else "N/A",
        audit_hash=audit_hash
    )
