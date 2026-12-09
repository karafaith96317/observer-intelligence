# AIdea Aletheia–Techne v0.2.0
Concept and original reference design: Kara Faith Sypen. AI-assisted revision, 2026-12-09.

Experimental standalone module; not wired into OI runtime. Original supplied v0.1 equation: 0.45E + 0.45L - 0.10D (maximum 90). Revised: 0.45E + 0.45L + 0.10(100-D). E and L >=95, D <=5, score >=95, policy pass and signed authorization are mandatory. Thresholds are provisional, not calibrated.

Dokimasia/Emet/Episteme represent evidence assessment; Logos coherence; Ethos/Nomos/Dharma policy; Phronesis authorization. These are modern analogies, not historical claims. The assessor must distinguish unknowns from contradictions and independently evaluate evidence; no such assessor is implemented here. Policy callback is a trusted dependency, not an ethical oracle.

Ed25519 binds scope, assessment digest, nonce and expiry (maximum 300 seconds) to a configured public key. The integrator must secure key provisioning, immutable input snapshots, clock and durable atomic nonce storage. SHA-256 is a digest, not a timestamp, authorship proof or persistent audit ledger. Blocked results currently use a generic digest and lack detailed failure provenance. No external actions are performed. Do not deploy without threat modeling and integration review.

Run from repository root: python -m pip install pytest cryptography; python -m pytest -q tests/test_aletheia_techne_v0_2.py. Tests are synthetic; execution and CI status pending. Review mutable inputs, callback trust, key rotation, replay persistence, policy version binding and expiry before integration.

Educational companion: https://github.com/karafaith96317/planetary-psychology
