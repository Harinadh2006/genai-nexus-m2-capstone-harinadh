# Campus Student Help Desk

An AI-powered, document-grounded question-answering system built with Python and Google Gemini. It helps students find answers to campus-related questions using information from official PDF documents.

The system retrieves relevant document sections, generates answers based on the retrieved content, and provides document and page references. When the required information is unavailable, it responds with **"I don't know"** rather than guessing.

---

## Project Overview

Students often need information about academic regulations, attendance requirements, examination procedures, fee payments, and refund policies.

Finding the correct information across multiple PDF documents can be time-consuming. Campus Student Help Desk addresses this problem through a Retrieval-Augmented Generation (RAG) approach.

### Objectives

- Extract information from PDF documents.
- Preserve document names and page references.
- Divide extracted content into meaningful chunks.
- Retrieve relevant information for student questions.
- Prioritize newer policy documents when relevant.
- Generate answers grounded in retrieved document content.
- Provide source references for verification.
- Decline questions when supporting information is unavailable.

## Key Features

### 1. PDF Document Ingestion
- Extracts text from PDF documents.
- Preserves document names and page numbers.
- Captures document dates when available.
- Skips empty PDF pages.

### 2. Document Chunking
- Divides extracted content into manageable chunks.
- Preserves document metadata.
- Supports meaningful retrieval of document content.

### 3. Intelligent Retrieval
- Uses keyword-based matching.
- Supports exact clause-number matching.
- Uses topic-based relevance scoring.
- Filters weak keyword matches.
- Considers document dates when ranking relevant information.

### 4. Grounded Answer Generation
- Integrates Google Gemini for answer generation.
- Supplies retrieved document context to the model.
- Instructs the model to answer using the provided context.
- Reduces unsupported or fabricated answers.

### 5. Source Attribution
Answers include supporting document names and page numbers whenever available.

### 6. Unknown Question Handling
When the required information is not available in the supplied documents, the system can respond:

`I don't know`

This helps prevent unsupported answers.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Google Gemini API | AI-based answer generation |
| Google Gen AI SDK | Gemini integration |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| Regular Expressions | Text processing and matching |
| unittest | Automated testing |
| Git and GitHub | Version control |

---

## System Architecture

```text
Student Question
       |
       v
     ask.py
       |
       v
helpdesk/pipeline.py
       |
       v
  PDF Ingestion
       |
       v
 Document Chunking
       |
       v
 Relevant Retrieval
       |
       v
Gemini Answer Generation
       |
       v
 Source Attribution
       |
       v
   Final Answer
```

## Project Structure

```text
genai-nexus-m2-capstone-harinadh/
|
|-- helpdesk/
|   |-- __init__.py
|   |-- pipeline.py
|   |-- ingestion.py
|   |-- chunking.py
|   |-- retrieval.py
|   |-- generation.py
|
|-- tests/
|   |-- test_ingestion.py
|   |-- test_chunking.py
|   |-- test_retrieval.py
|
|-- eval/
|   |-- test_set.json
|   |-- evaluate.py
|   |-- experiments.md
|
|-- ask.py
|-- run_questions.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

**Note:** The supplied data pack is stored locally and excluded from the public repository. Add the provided documents and question files to their expected locations before running the application and evaluation commands.

---

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/Harinadh2006/genai-nexus-m2-capstone-harinadh.git
```

### Step 2: Navigate to the Project

```bash
cd genai-nexus-m2-capstone-harinadh
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

**Important:** Never upload your actual `.env` file or API key to GitHub.

### Step 7: Add the Supplied Data Pack

Place the supplied PDF documents and question files in their expected local project locations.

The data pack is excluded from the public repository.

---

## Running the Application

### Ask a Single Question

```bash
python ask.py "What is the minimum attendance required for end-semester examinations?"
```

### Batch Question Processing

```bash
python run_questions.py data/questions/sample_questions.json results.json
```

This processes the supplied question set and saves the generated answers in `results.json`.

### Evaluation

If the supplied data pack includes `data/score.py`, run:

```bash
python data/score.py data/questions/sample_questions.json results.json
```

The evaluation checks answer correctness, source correctness, and whether the system correctly declines unsupported questions.

---

## Expected Output Format

The main `ask(question)` function returns a structured Python dictionary.

**Example — Supported Question**

```python
{
    "answer": "The required attendance is 80%.",
    "sources": [
        {
            "doc": "circular_AC-07-2026_attendance.pdf",
            "page": 1
        }
    ],
    "dont_know": False
}
```

**Example — Unsupported Question**

```python
{
    "answer": "I don't know",
    "sources": [],
    "dont_know": True
}
```

Actual answers and source references depend on the supplied documents and retrieved context.

---

## Testing

The project uses Python's built-in `unittest` framework.

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

### Latest Verified Test Results

| Test Module | Result |
|---|---:|
| PDF Ingestion | 3/3 PASS |
| Document Chunking | 5/5 PASS |
| Document Retrieval | 6/6 PASS |
| **Total** | **14/14 PASS** |

All 14 automated tests passed in the latest local verification.

## Official Sample Evaluation

The project was evaluated using the supplied 10-question evaluation set.

| Evaluation Metric | Score |
|---|---:|
| Correct Answers | 30/30 |
| Correct Source Attribution | 10/10 |
| Correct Unknown Question Handling | 10/10 |
| **Total Score** | **50/50** |
| **Overall Score** | **100%** |

The system successfully answered supported questions and declined questions requiring unavailable information in this evaluation.

These results apply to the tested sample set and do not guarantee perfect accuracy for every possible question.

---

## Retrieval Improvement Experiment

A topic-based retrieval improvement was implemented to reduce weak and unrelated keyword matches.

### Changes Implemented

- Added topic-specific document rules.
- Introduced topic-aware relevance scoring.
- Filtered weak keyword matches.
- Preserved exact clause-number matching.
- Retained document-date-based ranking.

### Verification

- Automated tests: 14/14 passed.
- Official sample evaluation: 50/50.
- Manual re-evaluation query: verified against relevant examination documents.

Detailed experiment observations are available in `eval/experiments.md`.

---

## Design Decisions

**Context-grounded answers:** The language model receives retrieved document content and is instructed to answer using the supplied context.

**Source-based responses:** Document names and page numbers help users verify the information.

**Newer policy consideration:** Document dates are considered during retrieval so newer relevant circulars can receive priority.

**Unknown handling:** The system is designed to decline questions when the available documents do not support an answer.

## Limitations

- Answer quality depends on the completeness and quality of supplied documents.
- PDF extraction can be affected by scanned pages, complex tables, or formatting.
- Retrieval quality depends on extracted text and matching logic.
- Gemini API availability and response quality can affect generation.
- The system does not independently verify policies against external websites.
- Questions outside the supplied documents may be declined.

## Future Enhancements

- Improve semantic retrieval.
- Improve extraction from tables and complex PDFs.
- Expand the evaluation dataset.
- Add more edge-case and regression tests.
- Improve retrieval for paraphrased questions.
- Support additional institutional documents.

## Security and Privacy

- API keys are stored in local environment variables.
- `.env` is excluded from version control.
- The supplied data pack is excluded from the public repository.
- The application uses the provided document collection as its knowledge source.

---

## Demo Video

**Project Demonstration:** https://youtu.be/Dll0PRx1-eE

---

## Project Information

| Detail | Information |
|---|---|
| Project Name | Campus Student Help Desk |
| Program | GenAI Nexus Fellowship |
| Module | Module 2 – Capstone Project |
| Developer | Harinadh Rowthu |
| Primary Language | Python |
| AI Integration | Google Gemini |

## GitHub Repository

[Campus Student Help Desk – GitHub](https://github.com/Harinadh2006/genai-nexus-m2-capstone-harinadh)

---

*Developed as a document-grounded AI question-answering system for campus student support.*