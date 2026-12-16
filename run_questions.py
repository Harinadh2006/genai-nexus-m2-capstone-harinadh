
import json
import sys
from pathlib import Path

from helpdesk.pipeline import ask


def main():
    if len(sys.argv) != 3:
        print(
            "Usage: python run_questions.py "
            "input_questions.json output_results.json"
        )
        return

    input_file = Path(sys.argv[1])
    output_file = Path(sys.argv[2])

    if not input_file.exists():
        print(f"Question file not found: {input_file}")
        return

    with input_file.open("r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    for item in questions:
        question_id = item["id"]
        question = item["question"]

        print(f"\nProcessing {question_id}: {question}")

        result = ask(question)

        results.append({
            "id": question_id,
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"],
            "dont_know": result["dont_know"]
        })

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print(f"\nCompleted {len(results)} questions.")
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    main()
