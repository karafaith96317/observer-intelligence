import time
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from src.aletheia_techne_v0_2 import AletheiaDiagnostic, AideaTechnePipeline, canonical, digest, VERSION

def fixture(drift=0, policy=True):
    key = Ed25519PrivateKey.generate()
    seen = set()
    def consume(nonce):
        if nonce in seen:
            return False
        seen.add(nonce)
        return True
    diag = AletheiaDiagnostic(100, 100, drift)
    pipeline = AideaTechnePipeline(lambda c,e: diag, lambda c,e: policy, key.public_key(), consume)
    evidence = ["synthetic fixture"]
    record = dict(version=VERSION, candidate="candidate", evidence=evidence,
                  diagnostics=dict(epistemic_grounding=100, logic_trace_coherence=100, distortion_drift=drift),
                  policy_passed=policy)
    auth = dict(scope="aletheia:release:v0.2.0", digest=digest(record), nonce="test", expires=time.time()+60)
    return pipeline, evidence, auth, key.sign(canonical(auth))

def test_normalization():
    assert AletheiaDiagnostic(100,100,0).integrity_score == 100
    assert AletheiaDiagnostic(100,100,54).integrity_score == 94.6

@pytest.mark.parametrize("value", [-1,101,float("nan"),float("inf"),True])
def test_invalid(value):
    with pytest.raises(ValueError):
        AletheiaDiagnostic(value,100,0)

def test_signed_release_and_replay():
    p,e,a,s = fixture()
    assert p.execute("candidate",e,a,s)["status"] == "AUTHORIZED"
    assert p.execute("candidate",e,a,s)["output"] is None

@pytest.mark.parametrize("drift,policy", [(54,True),(0,False)])
def test_gate(drift,policy):
    p,e,a,s = fixture(drift,policy)
    assert p.execute("candidate",e,a,s)["output"] is None

def test_missing_and_tampered():
    p,e,a,s = fixture()
    assert p.execute("candidate",e)["output"] is None
    assert p.execute("changed",e,a,s)["output"] is None
    assert p.execute("candidate",e,a,b"invalid")["output"] is None
    assert p.execute("candidate",[],a,s)["output"] is None
