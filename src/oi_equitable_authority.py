# Copyright (c) 2026 Kara Faith Sypen. All rights reserved.
# Subject to the applicable repository LICENSE; prior licenses unaffected.
"""EAAD v0.1: advisory, synthetic research checklist; never grants authority."""

from dataclasses import dataclass
from enum import Enum
import hashlib
import json


class Control(str, Enum):
    CONSENT = "consent_and_withdrawal"
    RESOURCE = "ownership_and_exact_scope"
    DELEGATION = "complete_delegation_and_beneficiary_chain"
    CONTRIBUTION = "credit_and_agreed_terms"
    WELFARE = "voluntary_contribution_and_harm_review"
    DISSENT = "dissent_appeal_and_nonretaliation"
    EVIDENCE = "evidence_boundary_and_independence"
    PRIVACY = "purpose_and_disclosure_limits"
    CONFLICT = "conflict_of_interest_review"


class Finding(str, Enum):
    PASS = "pass"
    FAIL = "fail"
    UNKNOWN = "unknown"
    CONTESTED = "contested"


class Recommendation(str, Enum):
    ELIGIBLE_FOR_AUTHORIZATION_REVIEW = "eligible_for_authorization_review"
    HOLD = "hold_for_review"
    REJECT_REQUEST = "reject_request"


def _identifier(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


@dataclass(frozen=True)
class Request:
    request_id: str
    resource_id: str
    action: str
    purpose: str
    originator_id: str
    executor_id: str
    authorizer_id: str
    intermediaries: tuple[str, ...]
    beneficiaries: tuple[str, ...]
    contributors: tuple[str, ...]

    @property
    def parties(self) -> frozenset[str]:
        return frozenset((self.originator_id, self.executor_id,
                          self.authorizer_id, *self.intermediaries,
                          *self.beneficiaries, *self.contributors))

    def valid(self) -> bool:
        scalars = (self.request_id, self.resource_id, self.action, self.purpose,
                   self.originator_id, self.executor_id, self.authorizer_id)
        groups = (self.intermediaries, self.beneficiaries, self.contributors)
        return (all(_identifier(v) for v in scalars)
                and all(isinstance(g, tuple) and all(_identifier(v) for v in g)
                        and len(set(g)) == len(g) for g in groups)
                and bool(self.beneficiaries) and bool(self.contributors)
                and self.authorizer_id not in {
                    self.originator_id, self.executor_id, *self.intermediaries,
                    *self.beneficiaries, *self.contributors
                })

    def fingerprint(self) -> str:
        """Deterministic binding only; a digest is not authentication."""
        return hashlib.sha256(json.dumps(
            self.__dict__, sort_keys=True, separators=(",", ":"),
            ensure_ascii=True, allow_nan=False,
        ).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Attestation:
    control: Control
    finding: Finding
    request_digest: str
    reviewer_id: str
    evidence_refs: tuple[str, ...]
    epistemic_label: str
    # Logical UTC epoch seconds, supplied by the caller's trusted clock.
    valid_from: int
    expires_at: int


@dataclass(frozen=True)
class Assessment:
    recommendation: Recommendation
    reasons: tuple[str, ...]
    verified_passes: int

    @property
    def execution_permitted(self) -> bool:
        # A checklist must never mint a token or enable execution.
        return False


def assess(request: Request, attestations: tuple[Attestation, ...], *,
           now: int, independent_reviewers: frozenset[str]) -> Assessment:
    """Assess structured review records, not people or raw allegations.

    Caller must independently authenticate records, evidence, reviewer identity,
    independence and current revocation state. The reviewer set represents
    reviewers cleared for this particular request by that trusted boundary.
    No signatures, evidence resolution, clock trust or enforcement is supplied
    by this module. An eligible result is not an execution authorization.
    """
    if (not isinstance(request, Request) or not request.valid()
            or type(now) is not int or not isinstance(attestations, tuple)
            or not isinstance(independent_reviewers, frozenset)
            or not all(_identifier(r) for r in independent_reviewers)
            or any(not isinstance(a, Attestation) or not isinstance(a.control, Control)
                   for a in attestations)):
        return Assessment(Recommendation.HOLD, ("invalid_input",), 0)

    digest = request.fingerprint()
    passes = 0
    holds = []
    failures = []
    for control in Control:
        records = [a for a in attestations if a.control == control]
        if len(records) != 1:
            holds.append(f"{control.value}:missing_or_duplicate")
            continue
        a = records[0]
        qualified = (
            isinstance(a.finding, Finding)
            and a.request_digest == digest
            and _identifier(a.reviewer_id)
            and a.reviewer_id in independent_reviewers
            and a.reviewer_id not in request.parties
            and isinstance(a.evidence_refs, tuple) and bool(a.evidence_refs)
            and all(_identifier(ref) for ref in a.evidence_refs)
            and a.epistemic_label == "externally_verified"
            and type(a.valid_from) is int and type(a.expires_at) is int
            and a.valid_from <= now < a.expires_at
        )
        if not qualified:
            holds.append(f"{control.value}:unqualified_evidence")
        elif a.finding is Finding.PASS:
            passes += 1
        elif a.finding is Finding.FAIL:
            failures.append(f"{control.value}:verified_control_failure")
        else:
            holds.append(f"{control.value}:{a.finding.value}")

    if failures:
        return Assessment(Recommendation.REJECT_REQUEST,
                          tuple(failures + holds), passes)
    if holds:
        return Assessment(Recommendation.HOLD, tuple(holds), passes)
    return Assessment(Recommendation.ELIGIBLE_FOR_AUTHORIZATION_REVIEW, (), passes)
