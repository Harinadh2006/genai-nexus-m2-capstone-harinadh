
def create_chunks(documents):
    chunks = []

    for doc in documents:
        text = doc["text"].strip()

        if not text:
            continue

        chunks.append({
            "doc": doc["doc"],
            "page": doc["page"],
            "date": doc.get("date", ""),
            "text": text
        })

    return chunks

