import unittest

from helpdesk.retrieval import search_chunks


class TestRetrieval(unittest.TestCase):

    def setUp(self):
        self.chunks = [
            {
                "doc": "nfit_academic_regulations_r2024.pdf",
                "page": 1,
                "date": "14 May 2024",
                "text": "Clause 4.3 describes academic regulations and attendance."
            },
            {
                "doc": "circular_AC-07-2026_attendance.pdf",
                "page": 1,
                "date": "2 June 2026",
                "text": "Attendance requirement is 80 percent. Medical condonation rules apply."
            },
            {
                "doc": "circular_EX-03-2026_examinations.pdf",
                "page": 1,
                "date": "10 November 2026",
                "text": "Examination photocopy and revaluation procedures."
            }
        ]

    def test_keyword_matching(self):
        results = search_chunks("attendance requirement", self.chunks)

        self.assertTrue(len(results) > 0)
        self.assertIn("attendance", results[0]["text"].lower())

    def test_exact_clause_matching(self):
        results = search_chunks("Explain clause 4.3", self.chunks)

        self.assertEqual(len(results), 1)
        self.assertIn("4.3", results[0]["text"])

    def test_latest_attendance_circular_priority(self):
        results = search_chunks("attendance rules", self.chunks)

        self.assertEqual(
            results[0]["doc"],
            "circular_AC-07-2026_attendance.pdf"
        )

    def test_empty_chunks(self):
        results = search_chunks("attendance rules", [])

        self.assertEqual(results, [])

    def test_top_k_limit(self):
        results = search_chunks(
            "attendance examination",
            self.chunks,
            top_k=1
        )

        self.assertLessEqual(len(results), 1)
    def test_unrelated_chunks_are_not_prioritized(self):
        results = search_chunks(
            "tuition fee refund",
            self.chunks
        )

        self.assertTrue(
            all(
                chunk["doc"] == "nfit_fee_and_refund_policy_2026-27.pdf"
                for chunk in results
            )
        )

if __name__ == "__main__":
    unittest.main()