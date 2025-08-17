import json, random, hashlib, time

def make_mock_proof(features_hash: str):
    # In a real prover, generate a SNARK proof the logits and contamination pass thresholds.
    return {
        "valid": True,
        "pi_hash": hashlib.sha256((features_hash + str(time.time())).encode()).hexdigest(),
        "scheme": "mock-scheme-v0"
    }

if __name__ == "__main__":
    proof = make_mock_proof("0xabc123")
    with open("/mnt/data/mock_proof.json", "w") as f:
        json.dump(proof, f, indent=2)
    print("Wrote /mnt/data/mock_proof.json")
