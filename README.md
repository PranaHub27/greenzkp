# GreenZKP: Proof‑of‑Segregation (PoSeg)

**One‑line:** Verifiable, privacy‑preserving *proofs of correct waste segregation* using on‑device AI + zero‑knowledge proofs (ZK), enabling EPR compliance, carbon credits, and fair rewards without sharing images.

## Why this is unique
Most solutions *assume* correct segregation or rely on manual audits. **GreenZKP** generates cryptographic proofs that a specific *bag/bin content* matched a target class (e.g., recyclable) and was not contaminated beyond a threshold **without revealing the image**. This unlocks trust for municipalities, MSMEs, and recyclers.

## Components
- **Mobile (Flutter)** – Capture short video or images, run lightweight CV model on-device, derive feature hash + class + confidence.
- **ZK Prover (circom/halo2 placeholder)** – Generates a proof that the model’s logits exceed class threshold and contamination score < τ, committed via Poseidon.
- **Backend (FastAPI)** – Verifies proof, stores event, issues GreenPoints, exposes APIs for dashboards & partners.
- **CV Model (PyTorch→ONNX)** – Tiny CNN/ViT-lite for recyclable vs. organic vs. e-waste + contamination detection (demo stub provided).
- **Docs** – Architecture, protocol spec, evaluation plan, roadmap.

> NOTE: This repo ships with **stubs** showcasing end-to-end flow; swap in real circuits/models later.

## Quickstart (Dev)
```bash
# 1) Backend
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# 2) ZK Demo (mock)
python zk/prover/mock_prover.py  # emits a fake proof.json

# 3) Simulate submission
python scripts/submit_sample_event.py
```

## API (excerpt)
- `POST /api/v1/proofs/verify` – Verify ZK proof + record event
- `GET  /api/v1/users/{id}/rewards` – Fetch GreenPoints
- `GET  /api/v1/analytics/overview` – Aggregates for dashboard

## Data
Sample `data/sample_events.csv` contains synthetic events to drive the dashboard.

## License
MIT
