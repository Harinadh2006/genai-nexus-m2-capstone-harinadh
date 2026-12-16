

import re
from datetime import datetime


STOP_WORDS = {
    "what", "is", "the", "of", "for", "in",
    "a", "an", "to", "and", "are", "how",
    "can", "i", "do", "does", "my", "tell",
    "me", "about", "please", "explain"
}


TOPIC_RULES = {
    "circular_AC-07-2026_attendance.pdf": {
        "attendance", "attend", "present", "absence",
        "condonation", "medical"
    },
    "circular_EX-03-2026_examinations.pdf": {
        "exam", "examination", "photocopy", "revaluation",
        "answer", "script", "timing", "hall"
    }
}


def get_date_score(date_text):
    try:
        date = datetime.strptime(date_text, "%d %B %Y")
        return date.toordinal()
    except (ValueError, TypeError):
        return 0


def search_chunks(question, chunks, top_k=4):
    question = question.lower()

    words = re.findall(r"\b[a-zA-Z0-9.]+\b", question)

    keywords = [
        word for word in words
        if word not in STOP_WORDS
    ]

    # Detect clause numbers like 4.3 or 6.4
    clause_match = re.search(
        r"\b(?:clause|section)?\s*(\d+\.\d+)\b",
        question
    )

    clause_number = (
        clause_match.group(1)
        if clause_match
        else None
    )

    results = []

    for chunk in chunks:
        text = chunk["text"].lower()
        doc_name = chunk["doc"]

        score = 0

        # 1. Keyword relevance
        for word in keywords:
            if word in text:
                score += min(text.count(word), 3)

        # 2. Exact clause number priority
        if clause_number:
            clause_pattern = (
                r"(?<!\d)" +
                re.escape(clause_number) +
                r"(?!\d)"
            )

            if re.search(clause_pattern, text):
                score += 20

        # 3. Relevant circular priority
        topic_words = TOPIC_RULES.get(doc_name, set())

        if any(word in topic_words for word in keywords):
            score += 10

        if score > 0:
            date_score = get_date_score(
                chunk.get("date", "")
            )

            # Check whether this chunk starts with
            # the exact requested clause number
            exact_clause = False

            if clause_number:
                clause_pattern = (
                    r"(?m)^\s*" +
                    re.escape(clause_number) +
                    r"(?:\s|$)"
                )

                exact_clause = bool(
                    re.search(clause_pattern, text)
                )

            results.append((
                score,
                date_score,
                chunk,
                exact_clause
            ))

    # 4. If exact clause is found, remove unrelated pages
    if clause_number:
        exact_results = [
            item for item in results
            if item[3]
        ]

        if exact_results:
            results = exact_results

    # 5. Sort by relevance, then document date
    results.sort(
        key=lambda item: (item[0], item[1]),
        reverse=True
    )

    # 6. Return top matching chunks
    return [
        item[2]
        for item in results[:top_k]
    ]
