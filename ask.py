

import sys
from helpdesk.pipeline import ask


def main():
    print("=" * 50)
    print(" NORTHFIELD INSTITUTE - STUDENT HELP DESK")
    print("=" * 50)

    if len(sys.argv) > 2:
        print('Usage: python ask.py "your question"')
        return

    if len(sys.argv) == 2:
        question = sys.argv[1].strip()
    else:
        question = input("\nEnter your question: ").strip()

    if not question:
        print("Please enter a valid question.")
        return

    result = ask(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(f"- {source['doc']} | Page {source['page']}")

    if not result["sources"]:
        print("No sources available.")

    print("\nDon't know:", result["dont_know"])


if __name__ == "__main__":
    main()
