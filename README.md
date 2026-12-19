
# Northfield Institute - Campus Student Help Desk

A Python-based AI-powered Campus Student Help Desk that answers student queries using official institute documents, retrieves relevant document sections, and generates grounded answers using Google Gemini.

The system is designed to provide reliable answers with document and page references while declining questions when the required information is unavailable.

## Project Overview

Students frequently need information about academic regulations, attendance requirements, examination procedures, fee payments, refunds, and other institutional policies.

Finding the correct information across multiple PDF documents can be difficult and time-consuming.

This project addresses that problem by building an AI-powered document question-answering system that:

- Extracts text from institutional PDF documents.
- Preserves document names, page numbers, and document dates.
- Splits extracted content into meaningful chunks.
- Retrieves relevant chunks based on student questions.
- Prioritizes relevant and newer policy documents.
- Generates answers using Google Gemini.
- Provides document and page references.
- Declines questions when sufficient supporting information is unavailable.

## Key Features

### 1. PDF Document Ingestion
- Extracts text from PDF documents.
- Preserves document names and page numbers.
- Captures document dates when available.
- Skips empty PDF pages.

### 2. Document Chunking
- Divides extracted text into manageable chunks.
- Preserves document metadata.
- Supports meaningful retrieval of document content.

### 3. Intelligent Retrieval
- Uses keyword-based matching.
- Supports exact clause-number matching.
- Uses topic-based relevance scoring.
- Filters weak keyword matches.
- Uses document dates to prioritize newer information.
- Supports newer circulars overriding older regulations when relevant.

### 4. Grounded Answer Generation
- Uses Google Gemini for answer generation.
- Provides retrieved document context to the model.
- Instructs the model to answer only using the supplied context.
- Avoids unsupported answers.

### 5. Source Attribution
Every generated answer includes supporting document names and page numbers whenever available.

### 6. Unknown Question Handling
When the required information is not available in the supplied documents, the system can return:

`I don't know`

This helps reduce unsupported or fabricated answers.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Google Gemini API | AI-based answer generation |
| Google Gen AI SDK | Gemini integration |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| Regular Expressions | Text processing and keyword matching |
| unittest | Automated testing |
| Git and GitHub | Version control |

## Project Architecture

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
Ã¢â€â€š
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ helpdesk/
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ __init__.py
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ pipeline.py
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ ingestion.py
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ chunking.py
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ retrieval.py
Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ generation.py
Ã¢â€â€š
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ tests/
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ test_ingestion.py
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ test_chunking.py
Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ test_retrieval.py
Ã¢â€â€š
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ eval/
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ test_set.json
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ evaluate.py
Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ experiments.md
Ã¢â€â€š
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ data/
Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ (Locally supplied documents and questions)
Ã¢â€â€š
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ ask.py
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ run_questions.py
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ requirements.txt
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ .env.example
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ .gitignore
Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ README.md
```

*Note: The data pack and locally supplied files are not included in the public repository.*

## Installation and Setup

### Prerequisites

- Python 3.10 or above.
- Git.
- Google Gemini API key.
- Windows, Linux, or macOS.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Harinadh2006/genai-nexus-m2-capstone-harinadh.git
```

### Step 2: Navigate to the Project

```bash
cd genai-nexus-m2-capstone-harinadh
```

### Step 3: Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Do not commit your actual `.env` file or API key to GitHub.

### Step 7: Add the Supplied Data Pack

Place the required institutional PDF documents and question files in their expected local project locations.

The data pack is excluded from the public repository.

## Running the Application

### Interactive Mode

Run:

```powershell
python ask.py
```

Enter a student question when prompted.

### Single Question Mode

Run:

```powershell
python ask.py "What is the minimum attendance required for end-semester examinations?"
```

### Batch Question Processing

Run:

```powershell
python run_questions.py data/questions/sample_questions.json results.json
```

This processes the supplied question set and saves the generated answers to `results.json`.

### Evaluation

Run:

```powershell
python data/score.py data/questions/sample_questions.json results.json
```

The evaluation checks answer correctness, source correctness, and whether the system correctly declines questions that cannot be answered.

## Expected Output Format

The main `ask(question)` function returns a structured Python dictionary.

Example:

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

For an unsupported question:

```python
{
    "answer": "I don't know",
    "sources": [],
    "dont_know": True
}
```

Actual answers and source references depend on the supplied documents and retrieved context.

## Testing

The project uses Python's built-in `unittest` framework.

Run all automated tests:

```powershell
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

The project was tested using the supplied 10-question evaluation set.

### Latest Verified Results

| Evaluation Metric | Score |
|---|---:|
| Correct Answers | 30/30 |
| Correct Source Attribution | 10/10 |
| Correct Unknown Question Handling | 10/10 |
| **Total Score** | **50/50** |
| **Overall Score** | **100%** |

The system successfully answered the supported questions and declined the questions requiring unavailable information in this evaluation.

These results represent the tested sample set and do not guarantee perfect accuracy for every possible question.

## Retrieval Improvement Experiment

A topic-based retrieval improvement was implemented to reduce weak and unrelated keyword matches.

### Changes Implemented

- Added topic-specific document rules.
- Introduced topic-aware relevance scoring.
- Filtered weak keyword matches.
- Preserved exact clause-number matching.
- Retained document-date-based ranking.

### Verification

- Automated test suite: 14/14 passed.
- Official sample evaluation: 50/50.
- Manual re-evaluation query: returned the relevant examination circular and academic regulations.

The official evaluation score remained 50/50 after the retrieval improvement.

Detailed experiment observations and comparisons are documented in `eval/experiments.md`.

## Important Design Decisions

### Context-Grounded Answers

The language model receives retrieved document content and is instructed to generate answers only from the supplied context.

### Source-Based Responses

The system returns document names and page numbers to help users verify the information.

### Handling Newer Policies

Document dates are considered during retrieval so newer policy documents can receive priority when relevant.

### Safe Unknown Handling

The system is designed to decline questions when the required information cannot be supported by the available documents.

## Limitations

- Answer quality depends on the quality and completeness of the supplied documents.
- PDF extraction may be affected by scanned pages, complex tables, or formatting.
- Retrieval depends on the relevance of the extracted text and matching logic.
- Gemini API availability and response quality can affect generation.
- The system does not independently verify policies against external websites.
- Questions outside the supplied institutional documents may be declined.

## Future Enhancements

- Improve semantic retrieval.
- Improve table and complex PDF extraction.
- Expand the evaluation dataset.
- Add more edge-case and regression tests.
- Improve retrieval relevance for paraphrased questions.
- Extend support for additional institutional documents.

## Security and Privacy

- API keys are stored in local environment variables.
- `.env` is excluded from version control.
- Supplied institutional data is not committed to the public repository.
- The application uses the provided document collection as its knowledge source.

## Repository

GitHub:

https://github.com/Harinadh2006/genai-nexus-m2-capstone-harinadh

## Project Information

**Project:** Campus Student Help Desk

**Program:** GenAI Nexus Fellowship

**Module:** Module 2 Ã¢â‚¬â€œ Capstone Project

**Developer:** Harinadh Rowthu

**Primary Language:** Python

**AI Integration:** Google Gemini

---

*Developed as a document-grounded AI question-answering system for campus student support.*


