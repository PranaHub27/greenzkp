import requests, json, time, random

payload = {
    "user_id": "demo_user",
    "bin_id": "bin_001",
    "timestamp": time.time(),
    "model_commitment": "0xabc123",
    "class_label": "recyclable",
    "confidence": 0.92,
    "contamination_score": 0.12,
    "zk_proof": {"valid": True, "pi_hash": "0xdeadbeef"},
    "public_inputs": {"threshold": 0.75, "class_index": 1}
}

print("POSTing to backend...")
r = requests.post("http://localhost:8000/api/v1/proofs/verify", json=payload)
print(r.status_code, r.text)
