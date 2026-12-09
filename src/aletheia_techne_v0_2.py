"""AIdea Aletheia–Techne v0.2.0. Concept attribution: Kara Faith Sypen.
Experimental release assessment; no external action or truth certification.
"""
from dataclasses import dataclass, asdict
import hashlib
import json
import math
import time
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

VERSION = "0.2.0"

@dataclass(frozen=True)
class AletheiaDiagnostic:
    epistemic_grounding: float
    logic_trace_coherence: float
    distortion_drift: float

    def __post_init__(self):
        for value in asdict(self).values():
            if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 100:
                raise ValueError("Diagnostic values must be finite numbers in [0,100]")

    @property
    def integrity_score(self):
        return round(self.epistemic_grounding * .45 + self.logic_trace_coherence * .45 + (100-self.distortion_drift)*.10, 2)

def canonical(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def digest(record):
    return hashlib.sha256(canonical(record)).hexdigest()

class AideaTechnePipeline:
    """Trusted assessor and policy callbacks are integration dependencies.
    The caller must supply a durable atomic nonce consumer and trusted public key.
    """
    def __init__(self, assessor, policy, public_key: Ed25519PublicKey, consume_nonce):
        self.assessor = assessor
        self.policy = policy
        self.public_key = public_key
        self.consume_nonce = consume_nonce

    def execute(self, candidate, evidence, authorization=None, signature=None):
        record = {"version": VERSION, "candidate": candidate, "evidence": evidence}
        result = {"output": None, "status": "BLOCKED"}
        try:
            assessment = self.assessor(candidate, evidence)
            if not isinstance(assessment, AletheiaDiagnostic):
                raise ValueError("Missing assessment")
            record["diagnostics"] = asdict(assessment)
            record["policy_passed"] = self.policy(candidate, evidence) is True
            result["integrity_score"] = assessment.integrity_score
            if not evidence or not record["policy_passed"] or not (
                assessment.epistemic_grounding >= 95 and
                assessment.logic_trace_coherence >= 95 and
                assessment.distortion_drift <= 5 and
                assessment.integrity_score >= 95
            ):
                raise ValueError("Evidence or policy gate failed")
            if not isinstance(authorization, dict) or not isinstance(signature, bytes):
                raise ValueError("Missing signed authorization")
            if set(authorization) != {"scope", "digest", "nonce", "expires"}:
                raise ValueError("Invalid authorization schema")
            now = time.time()
            expiry = authorization["expires"]
            if (authorization["scope"] != "aletheia:release:v0.2.0" or
                authorization["digest"] != digest(record) or
                type(expiry) not in (int, float) or not math.isfinite(expiry) or
                not now < expiry <= now + 300 or
                not isinstance(authorization["nonce"], str) or not authorization["nonce"]):
                raise ValueError("Invalid authorization")
            self.public_key.verify(signature, canonical(authorization))
            if self.consume_nonce(authorization["nonce"]) is not True:
                raise ValueError("Nonce rejected")
            result.update(output=candidate, status="AUTHORIZED")
        except Exception:
            # Fail closed, including dependency errors. Do not leak candidate on rejection.
            pass
        result["audit_sha256"] = digest({"assessment_sha256": digest(record), "status": result["status"]}) if result["status"] == "AUTHORIZED" else digest({"version": VERSION, "status": "BLOCKED"})
        return result
