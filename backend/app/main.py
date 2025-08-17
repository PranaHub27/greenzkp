from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import json, time, hashlib, random

app = FastAPI(title="GreenZKP Backend", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProofPayload(BaseModel):
    user_id: str
    bin_id: str
    timestamp: float = Field(default_factory=lambda: time.time())
    model_commitment: str  # hex string commit of features
    class_label: str       # e.g. recyclable|organic|ewaste
    confidence: float
    contamination_score: float
    zk_proof: dict         # mock proof
    public_inputs: dict

class VerifyResponse(BaseModel):
    verified: bool
    greenpoints_awarded: int
    event_id: str

# ---- In-memory store (demo) ----
EVENTS: List[dict] = []
USERS = {}

def mock_verify_proof(proof: dict, public_inputs: dict) -> bool:
    # DEMO: accept if it contains a field 'valid': True
    return proof.get("valid", False)

def compute_event_id(payload: ProofPayload) -> str:
    h = hashlib.sha256()
    h.update(json.dumps(payload.model_dump(), sort_keys=True).encode("utf-8"))
    return h.hexdigest()[:16]

@app.post("/api/v1/proofs/verify", response_model=VerifyResponse)
def verify_proof(payload: ProofPayload):
    if payload.confidence < 0.75 or payload.contamination_score > 0.25:
        raise HTTPException(status_code=400, detail="Quality gates failed")
    if not mock_verify_proof(payload.zk_proof, payload.public_inputs):
        raise HTTPException(status_code=400, detail="Invalid ZK proof")

    event_id = compute_event_id(payload)
    EVENTS.append(payload.model_dump())
    USERS.setdefault(payload.user_id, 0)
    reward = 10 if payload.class_label == "recyclable" else 6
    USERS[payload.user_id] += reward
    return VerifyResponse(verified=True, greenpoints_awarded=reward, event_id=event_id)

@app.get("/api/v1/users/{user_id}/rewards")
def get_rewards(user_id: str):
    return {"user_id": user_id, "greenpoints": USERS.get(user_id, 0)}

@app.get("/api/v1/analytics/overview")
def analytics_overview():
    total = len(EVENTS)
    by_class = {}
    for e in EVENTS:
        by_class[e["class_label"]] = by_class.get(e["class_label"], 0) + 1
    return {
        "total_events": total,
        "by_class": by_class,
        "users": len(USERS),
    }
