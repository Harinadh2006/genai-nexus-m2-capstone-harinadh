
import re


def search_chunks(question, chunks, top_k=4):
    words = re.findall(r"\b[a-zA-Z0-9.]+\b", question.lower())

    stop_words = {
        "what", "is", "the", "of", "for", "in",
        "a", "an", "to", "and", "are", "how",
        "can", "i", "do", "does", "my"
    }

    keywords = [word for word in words if word not in stop_words]

    results = []

    for chunk in chunks:
        text = chunk["text"].lower()
        score = sum(text.count(word) for word in keywords)

        if score > 0:
            results.append((score, chunk))

    results.sort(key=lambda item: item[0], reverse=True)

    return [chunk for score, chunk in results[:top_k]]
