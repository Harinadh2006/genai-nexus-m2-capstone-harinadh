from pathlib import Path
import unittest
from unittest.mock import patch, MagicMock

from helpdesk.ingestion import extract_pdf_text


class TestIngestion(unittest.TestCase):

    @patch("helpdesk.ingestion.PdfReader")
    @patch("helpdesk.ingestion.Path.glob")
    def test_pdf_page_extraction(self, mock_glob, mock_reader):
        mock_glob.return_value = [Path("sample.pdf")]

        page = MagicMock()
        page.extract_text.return_value = (
            "Issued on: 2 June 2026\nAttendance rules"
        )

        reader = MagicMock()
        reader.pages = [page]
        mock_reader.return_value = reader

        result = extract_pdf_text("fake_data")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["page"], 1)
        self.assertIn("Attendance rules", result[0]["text"])
        self.assertEqual(result[0]["date"], "2 June 2026")

    @patch("helpdesk.ingestion.PdfReader")
    @patch("helpdesk.ingestion.Path.glob")
    def test_empty_pdf_page_is_skipped(self, mock_glob, mock_reader):
        mock_glob.return_value = [Path("sample.pdf")]

        page = MagicMock()
        page.extract_text.return_value = ""

        reader = MagicMock()
        reader.pages = [page]
        mock_reader.return_value = reader

        result = extract_pdf_text("fake_data")

        self.assertEqual(result, [])

    @patch("helpdesk.ingestion.PdfReader")
    @patch("helpdesk.ingestion.Path.glob")
    def test_multiple_pages(self, mock_glob, mock_reader):
        mock_glob.return_value = [Path("sample.pdf")]

        page1 = MagicMock()
        page1.extract_text.return_value = "First page content"

        page2 = MagicMock()
        page2.extract_text.return_value = "Second page content"

        reader = MagicMock()
        reader.pages = [page1, page2]
        mock_reader.return_value = reader

        result = extract_pdf_text("fake_data")

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["page"], 1)
        self.assertEqual(result[1]["page"], 2)


if __name__ == "__main__":
    unittest.main()