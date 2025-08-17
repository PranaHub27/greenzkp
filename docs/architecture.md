# Architecture & Protocol

```mermaid
flowchart LR
A[User Mobile App] -->|Frames -> on-device model| B[Feature Vector + Predictions]
B --> C[Commitment (Poseidon)]
C --> D[ZK Prover]
D -->|Proof + public inputs| E[Backend Verifier]
E --> F[(DB & Ledger)]
E --> G[Rewards Engine]
G --> H[User Wallet]
```

**Quality Gates:** confidence ≥ 0.75, contamination ≤ 0.25 (configurable).

**Threats & Mitigations**
- Replay → nonce per event + time-bounded proofs
- Spoofed images → liveness checks, sensor fusion (weight, IMU), random prompts
- Model extraction → quantization + TEEs (roadmap)
