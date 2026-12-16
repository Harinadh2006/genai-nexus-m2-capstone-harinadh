

import json
import sys
from pathlib import Path


def normalize(text):
    return text.lower().replace(",", "").replace(" ", "")


def evaluate(results_file, test_file):
    results_path = Path(results_file)
    tests_path = Path(test_file)

    if not results_path.exists():
        print("Results file not found.")
        return

    if not tests_path.exists():
        print("Test set file not found.")
        return

    with results_path.open("r", encoding="utf-8") as file:
        results = json.load(file)

    with tests_path.open("r", encoding="utf-8") as file:
        tests = json.load(file)

    result_map = {
        item["id"]: item
        for item in results
    }

    passed = 0

    print("\nCAMPUS STUDENT HELP DESK - EVALUATION")
    print("=" * 50)

    for test in tests:
        question_id = test["id"]
        result = result_map.get(question_id)

        if result is None:
            print(f"{question_id}: FAIL - Result missing")
            continue

        answer = normalize(result["answer"])

        expected_keywords = [
            normalize(word)
            for word in test["expected_keywords"]
        ]

        keywords_ok = all(
            word in answer
            for word in expected_keywords
        )

        expected_doc = test["expected_doc"]

        source_docs = [
            source["doc"]
            for source in result["sources"]
        ]

        source_ok = (
            expected_doc == ""
            or expected_doc in source_docs
        )

        dont_know_ok = (
            result["dont_know"]
            == test["expected_dont_know"]
        )

        test_passed = (
            keywords_ok
            and source_ok
            and dont_know_ok
        )

        if test_passed:
            passed += 1
            print(f"{question_id}: PASS")
        else:
            print(f"{question_id}: FAIL")
            print(f"  Keywords correct: {keywords_ok}")
            print(f"  Source correct: {source_ok}")
            print(f"  Don't know correct: {dont_know_ok}")

        if not keywords_ok:
            print("  Missing keywords:")
            for word in expected_keywords:
                if word not in answer:
                    print(f"   - {word}")

    total = len(tests)
    accuracy = (passed / total * 100) if total else 0

    print("=" * 50)
    print(f"Passed: {passed}/{total}")
    print(f"Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(
            "Usage: python eval/evaluate.py "
            "results.json eval/test_set.json"
        )
    else:
        evaluate(sys.argv[1], sys.argv[2])
