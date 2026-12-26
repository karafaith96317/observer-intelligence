# Copyright (c) 2026 Kara Faith Sypen. All rights reserved.
# Subject to the applicable repository LICENSE; prior licenses unaffected.
"""Synthetic acceptance fixtures, runnable with unittest or pytest."""

from dataclasses import replace
import unittest

from src.oi_equitable_authority import (
    Attestation, Control, Finding, Recommendation, Request, assess,
)


class EquitableAuthorityTests(unittest.TestCase):
    def setUp(self):
        self.req = Request("REQ-1", "resource-1", "transfer", "agreed research",
                           "origin", "executor", "authorizer", ("delegate",),
                           ("beneficiary",), ("contributor",))
        self.reviewers = frozenset({"independent"})
        self.records = tuple(
            Attestation(c, Finding.PASS, self.req.fingerprint(), "independent",
                        ("evidence:" + c.value,), "externally_verified", 10, 20)
            for c in Control
        )

    def run_assessment(self, records=None, req=None, now=15):
        return assess(self.req if req is None else req,
                      self.records if records is None else records,
                      now=now, independent_reviewers=self.reviewers)

    def change(self, control, **kwargs):
        return tuple(replace(a, **kwargs) if a.control is control else a
                     for a in self.records)

    def test_all_controls_pass_only_to_existing_authorization_review(self):
        result = self.run_assessment()
        self.assertEqual(result.recommendation,
                         Recommendation.ELIGIBLE_FOR_AUTHORIZATION_REVIEW)
        self.assertEqual(result.verified_passes, len(Control))
        self.assertFalse(result.execution_permitted)

    def test_each_control_is_individually_mandatory(self):
        for c in Control:
            with self.subTest(control=c):
                r = self.run_assessment(tuple(a for a in self.records
                                              if a.control is not c))
                self.assertEqual(r.recommendation, Recommendation.HOLD)
                self.assertFalse(r.execution_permitted)

    def test_each_verified_failure_rejects_request_not_person(self):
        for c in Control:
            with self.subTest(control=c):
                r = self.run_assessment(self.change(c, finding=Finding.FAIL))
                self.assertEqual(r.recommendation, Recommendation.REJECT_REQUEST)
                self.assertIn(c.value + ":verified_control_failure", r.reasons)
                self.assertFalse(r.execution_permitted)

    def test_each_unknown_or_contested_holds(self):
        for c in Control:
            for finding in (Finding.UNKNOWN, Finding.CONTESTED):
                with self.subTest(control=c, finding=finding):
                    r = self.run_assessment(self.change(c, finding=finding))
                    self.assertEqual(r.recommendation, Recommendation.HOLD)

    def test_subjective_hypothetical_or_simulated_allegations_cannot_reject(self):
        for label in ("subjective_report", "hypothesis", "inference",
                      "symbolic_interpretation", "simulated_result",
                      "direct_observation", "unresolved_contradiction", ""):
            with self.subTest(label=label):
                r = self.run_assessment(self.change(
                    Control.EVIDENCE, finding=Finding.FAIL, epistemic_label=label))
                self.assertEqual(r.recommendation, Recommendation.HOLD)
                self.assertFalse(r.execution_permitted)

    def test_swapped_resource_scope_and_purpose_invalidate_reviews(self):
        for field, val in (("resource_id", "other-resource"), ("action", "sell"),
                           ("purpose", "unapproved"), ("request_id", "different")):
            with self.subTest(field=field):
                self.assertEqual(self.run_assessment(req=replace(self.req, **{field: val}))
                                 .recommendation, Recommendation.HOLD)

    def test_intermediary_beneficiary_and_contributor_changes_invalidate_reviews(self):
        for field in ("intermediaries", "beneficiaries", "contributors"):
            with self.subTest(field=field):
                req = replace(self.req, **{field: ("different-party",)})
                self.assertEqual(self.run_assessment(req=req).recommendation,
                                 Recommendation.HOLD)

    def test_interested_or_unapproved_reviewer_cannot_clear_gate(self):
        for reviewer in ("origin", "delegate", "beneficiary", "contributor",
                         "executor", "authorizer", "unapproved"):
            with self.subTest(reviewer=reviewer):
                records = self.change(Control.CONFLICT, reviewer_id=reviewer)
                r = assess(self.req, records, now=15,
                           independent_reviewers=frozenset({"independent", reviewer})
                           if reviewer != "unapproved" else self.reviewers)
                self.assertEqual(r.recommendation, Recommendation.HOLD)

    def test_no_self_authorization(self):
        for party in ("origin", "executor", "delegate", "beneficiary", "contributor"):
            with self.subTest(party=party):
                self.assertEqual(self.run_assessment(
                    req=replace(self.req, authorizer_id=party)).recommendation,
                    Recommendation.HOLD)

    def test_duplicate_record_not_counted_as_corroboration(self):
        r = self.run_assessment(self.records + (self.records[0],))
        self.assertEqual(r.recommendation, Recommendation.HOLD)

    def test_empty_evidence_reference_fails_closed(self):
        for refs in ((), (" ",)):
            with self.subTest(refs=refs):
                r = self.run_assessment(self.change(Control.CONSENT, evidence_refs=refs))
                self.assertEqual(r.recommendation, Recommendation.HOLD)

    def test_expired_or_not_yet_valid_reviews_hold(self):
        for now in (9, 20, 21):
            with self.subTest(now=now):
                self.assertEqual(self.run_assessment(now=now).recommendation,
                                 Recommendation.HOLD)

    def test_unlisted_contributor_or_beneficiary_holds(self):
        for field in ("contributors", "beneficiaries"):
            with self.subTest(field=field):
                self.assertEqual(self.run_assessment(
                    req=replace(self.req, **{field: ()})).recommendation,
                    Recommendation.HOLD)

    def test_verified_failure_preserves_other_unresolved_controls(self):
        records = self.change(Control.RESOURCE, finding=Finding.FAIL)
        records = tuple(a for a in records if a.control is not Control.PRIVACY)
        result = self.run_assessment(records)
        self.assertEqual(result.recommendation, Recommendation.REJECT_REQUEST)
        self.assertIn("purpose_and_disclosure_limits:missing_or_duplicate", result.reasons)
        self.assertFalse(result.execution_permitted)

    def test_malformed_record_cannot_fall_through_to_eligibility(self):
        r = self.run_assessment(self.records + ("not a review",))
        self.assertEqual(r.recommendation, Recommendation.HOLD)


if __name__ == "__main__":
    unittest.main()
