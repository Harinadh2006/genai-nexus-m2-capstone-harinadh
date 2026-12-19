
import re
from datetime import datetime


STOP_WORDS = {
    "what", "is", "the", "of", "for", "in",
    "a", "an", "to", "and", "are", "how",
    "can", "i", "do", "does", "my", "tell",
    "me", "about", "please", "explain",
    "if", "will", "be", "get", "much"
}


TOPIC_RULES = {
    "circular_AC-07-2026_attendance.pdf": {
        "attendance", "attend", "present", "absence",
        "condonation", "medical"
    },
    "circular_EX-03-2026_examinations.pdf": {
        "exam", "examination", "photocopy", "revaluation",
        "answer", "script", "timing", "hall"
    },
    "nfit_fee_and_refund_policy_2026-27.pdf": {
        "fee", "fees", "tuition", "refund", "withdraw",
        "withdrawal", "payment", "installment"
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

    # Identify the requested topic from the question
    question_topics = set()

    for topic_words in TOPIC_RULES.values():
        if any(word in topic_words for word in keywords):
            question_topics.update(topic_words.intersection(keywords))

    for chunk in chunks:
        text = chunk["text"].lower()
        doc_name = chunk["doc"]

        # Count meaningful keyword matches
        matched_keywords = [
            word for word in keywords
            if re.search(
                r"\b" + re.escape(word) + r"\b",
                text
            )
        ]

        keyword_score = 0

        for word in matched_keywords:
            keyword_score += min(text.count(word), 3)

        # Exact clause matching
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

        # Reject weak matches BEFORE adding topic bonus
        if not exact_clause and keyword_score < 2:
            continue

        score = keyword_score

        if exact_clause:
            score += 30

        # Add topic bonus only to the matching document
        document_topics = TOPIC_RULES.get(doc_name, set())

        if question_topics.intersection(document_topics):
            score += 10

        date_score = get_date_score(
            chunk.get("date", "")
        )

        results.append((
            score,
            date_score,
            chunk,
            exact_clause
        ))

    # Keep exact clause matches when available
    if clause_number:
        exact_results = [
            item for item in results
            if item[3]
        ]

        if exact_results:
            results = exact_results

    # Sort by relevance, then document date
    results.sort(
        key=lambda item: (item[0], item[1]),
        reverse=True
    )

    return [
        item[2]
        for item in results[:top_k]
    ]
