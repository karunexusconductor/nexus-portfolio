# SPDX-License-Identifier: MIT
import unittest

from workflow import Evidence, review


class WorkflowTests(unittest.TestCase):
    def test_agreement_and_reproducible_provenance(self):
        reader = lambda record: Evidence(record, "available")
        first = review("synthetic-001", reader, reader)
        self.assertEqual(first.status, "agreed")
        self.assertEqual(first, review("synthetic-001", reader, reader))
        self.assertEqual(len(first.evidence_digests), 2)

    def test_disagreement_wrong_identity_and_unavailable_source(self):
        available = lambda record: Evidence(record, "available")

        def failed(_record):
            raise OSError("fixture unavailable")

        for other in (
            lambda record: Evidence(record, "unavailable"),
            lambda _record: Evidence("different", "available"),
            failed,
        ):
            with self.subTest(other=other):
                self.assertEqual(review("synthetic-001", available, other).status, "needs_review")
