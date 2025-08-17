# ZK Prover (Stub)

This folder holds circuits and prover code. For demo:
- `prover/mock_prover.py` emits a **mock** proof.Roadmap:
1. **Constraint system**: Prove (a) argmax class == target, (b) logit[target] ≥ τ, (c) contamination ≤ τ_c.
2. **Commitments**: Poseidon commit of quantized feature vector.
3. **Scheme**: Groth16/Plonk/Halo2 with circom/gnark/halo2.
4. **Verifier**: Smart contract (optional) + FastAPI native verifier.
