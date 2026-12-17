
# Campus Student Help Desk

An AI-powered Campus Student Help Desk built using Python, PDF document processing, and Google Gemini API.

The system answers student questions using official institute documents and provides document-level source citations with page numbers.

## Project Overview

The Campus Student Help Desk helps students find information about:

- Academic regulations
- Attendance requirements
- Examination policies
- Fee and refund policies
- Academic procedures

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from PDF documents before generating answers.

## Key Features

- PDF text extraction using PyPDF
- Page-level document tracking
- Document chunking
- Keyword-based information retrieval
- Clause number matching
- Date-based document ranking
- Gemini-powered answer generation
- Source citations with PDF filename and page number
- Unsupported question handling
- Prediction and modification request refusal
- Interactive terminal question answering
- Batch question processing
- Automated evaluation system

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyPDF | PDF text extraction |
| Google Gemini API | Answer generation |
| python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Source code hosting |

## Project Structure

```text
genai-nexus-m2-capstone-harinadh/
│
├── helpdesk/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── chunking.py
│   ├── retrieval.py
│   ├── generation.py
│   └── pipeline.py
│
├── eval/
│   ├── evaluate.py
│   ├── test_set.json
│   └── experiments.md
│
├── data/
│   ├── documents/
│   └── questions/
│
├── ask.py
├── run_questions.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

Note: The data directory contains the provided local data pack and is excluded from the public Git repository.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Harinadh2006/genai-nexus-m2-capstone-harinadh.git
```

### 2. Open the project directory

```bash
cd genai-nexus-m2-capstone-harinadh
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## API Configuration

1. Create a `.env` file in the project root.
2. Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

3. Never upload the `.env` file to GitHub.

The project uses environment variables to keep API credentials separate from source code.

## Running the Application

### Interactive question answering

```bash
python ask.py
```

Enter a student question when prompted.

The system displays:
- Generated answer
- Source PDF filename
- Source page number
- Don't-know status

### Batch question processing

```bash
python run_questions.py data/questions/sample_questions.json results.json
```

This processes the sample questions and saves the generated answers in `results.json`.

## Evaluation

Run the evaluation script:

```bash
python eval/evaluate.py results.json eval/test_set.json
```

The evaluator checks:

- Expected answer keywords
- Expected source document
- Don't-know classification

### Current Evaluation Result

### Current Official Evaluation Result

The project was evaluated using the official scoring script provided with the capstone data pack.

| Metric | Result |
|---|---:|
| Total test questions | 10 |
| Correct answers | 30/30 |
| Right sources | 10/10 |
| Correct refusals | 10/10 |
| **Total Score** | **50/50 (100%)** |

All 10 official test cases passed, including document-based questions, source verification, and unsupported/prediction question refusals.

Note: This score represents performance on the provided 10-question evaluation set and does not guarantee real-world accuracy.

The system also supports source-based calculations. For example, it calculates a 50% tuition refund from the documented semester tuition fee and includes the calculated amount in its answer.


## Retrieval Experiment

A Top K comparison was conducted.

| Configuration | Accuracy |
|---|---:|
| Top K = 4 | 100% |
| Top K = 2 | 100% |

Both configurations achieved the same result on the current test set. Top K = 4 was restored as the final configuration.

More details are available in `eval/experiments.md`.

## System Workflow

1. Load PDF documents.
2. Extract text while preserving page information.
3. Create document chunks.
4. Retrieve relevant chunks for a student question.
5. Send retrieved context to Gemini.
6. Generate a grounded answer.
7. Return the answer with source citations.

## Limitations

- Answers depend on the provided PDF documents.
- Unsupported information is not assumed.
- Individual academic decisions are not predicted.
- Official records and policies cannot be modified by the assistant.
- Evaluation accuracy is limited to the available test cases.

## Future Improvements

- Semantic search and embedding-based retrieval
- Improved table-aware document processing
- More evaluation questions
- Retrieval relevance threshold
- Better handling of conflicting document versions

## Author

**Harinadh Rowthu**

B.Tech - Computer Science and Engineering (Data Science)

KKR & KSR Institute of Technology and Sciences

## Project

GenAI Nexus Fellowship - Module 2 Capstone

**Campus Student Help Desk**

---

## Viva and Demo Guide

### 5-Minute Live Demonstration

1. Activate the Python virtual environment.
2. Run the application using `python ask.py`.
3. Ask a question about attendance rules.
4. Show the generated answer with document name and page number.
5. Ask an unsupported question, such as the Dean's phone number.
6. Demonstrate that the system responds with "I don't know" instead of guessing.
7. Run the batch evaluation using the sample questions.

### 10-Minute Code Explanation

| Module | Responsibility |
|---|---|
| `ingestion.py` | Extracts text and page information from PDFs using PyPDF. |
| `chunking.py` | Organizes extracted page text into chunks. |
| `retrieval.py` | Finds relevant chunks using keyword and clause matching. |
| `generation.py` | Generates grounded answers using the Gemini API. |
| `pipeline.py` | Connects ingestion, chunking, retrieval and generation. |
| `ask.py` | Provides the interactive terminal interface. |
| `run_questions.py` | Processes multiple evaluation questions. |
| `eval/evaluate.py` | Evaluates answers, sources and refusal behavior. |

### Important Technical Concepts

- **RAG:** Retrieval-Augmented Generation combines document retrieval with answer generation.
- **Grounded answers:** Responses are generated using retrieved document content.
- **Source attribution:** Each supported answer includes its document name and page number.
- **Safe refusal:** Unsupported questions and individual decision predictions are not answered with guesses.
- **Date priority:** Newer applicable circulars receive priority over older regulations.
- **Unit testing:** Python unittest verifies ingestion, chunking and retrieval behavior.

### Test Results

- Official evaluation: 50/50 (100%) on the provided 10-question test set.
- Automated unit tests: 13/13 passed.
- Retrieval experiment: Top K = 4 and Top K = 2 both achieved 10/10 on the current custom evaluation set.

### Important Note

Evaluation results demonstrate performance only on the supplied test cases. They do not guarantee accuracy for every possible student question.
