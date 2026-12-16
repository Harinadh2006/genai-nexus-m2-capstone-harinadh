
from pathlib import Path
from pypdf import PdfReader
import re


def extract_pdf_text(data_dir):
    documents = []

    pdf_folder = Path(data_dir) / "documents"

    for pdf_file in pdf_folder.glob("*.pdf"):
        reader = PdfReader(str(pdf_file))
        pages = []

        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                pages.append({
                    "doc": pdf_file.name,
                    "page": page_num,
                    "text": text
                })

        full_text = "\n".join(p["text"] for p in pages)

        date_match = re.search(
            r"(?:Date|Issued on|Approved by the Academic Council on)\s*:?\s*([0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4})",
            full_text,
            re.IGNORECASE
        )

        doc_date = date_match.group(1).strip() if date_match else ""

        for item in pages:
            item["date"] = doc_date
            documents.append(item)

    return documents

