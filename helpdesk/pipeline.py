
from helpdesk.ingestion import extract_pdf_text
from helpdesk.chunking import create_chunks
from helpdesk.retrieval import search_chunks
from helpdesk.generation import generate_answer


def ask(question, data_dir="data"):
    """
    Answer a student question using campus PDF documents.
    """

    # Step 1: Extract text from PDF documents
    documents = extract_pdf_text(data_dir)

    # Step 2: Convert extracted text into chunks
    chunks = create_chunks(documents)

    # Step 3: Retrieve relevant chunks
    relevant_chunks = search_chunks(question, chunks)

    # Step 4: Generate an answer using Gemini
    result = generate_answer(question, relevant_chunks)

    return result
