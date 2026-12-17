import unittest

from helpdesk.chunking import create_chunks


class TestChunking(unittest.TestCase):

    def test_empty_documents(self):
        result = create_chunks([])
        self.assertEqual(result, [])

    def test_single_document(self):
        documents = [{
            "doc": "sample.pdf",
            "page": 1,
            "date": "1 April 2026",
            "text": "This is a sample document."
        }]

        result = create_chunks(documents)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["doc"], "sample.pdf")
        self.assertEqual(result[0]["page"], 1)

    def test_multiple_pages(self):
        documents = [
            {
                "doc": "sample.pdf",
                "page": 1,
                "date": "1 April 2026",
                "text": "First page"
            },
            {
                "doc": "sample.pdf",
                "page": 2,
                "date": "1 April 2026",
                "text": "Second page"
            }
        ]

        result = create_chunks(documents)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[1]["page"], 2)

    def test_empty_text_is_skipped(self):
        documents = [{
            "doc": "sample.pdf",
            "page": 1,
            "date": "",
            "text": "   "
        }]

        result = create_chunks(documents)

        self.assertEqual(result, [])

    def test_date_preservation(self):
        documents = [{
            "doc": "sample.pdf",
            "page": 1,
            "date": "1 April 2026",
            "text": "Important information"
        }]

        result = create_chunks(documents)

        self.assertEqual(
            result[0]["date"],
            "1 April 2026"
        )


if __name__ == "__main__":
    unittest.main()