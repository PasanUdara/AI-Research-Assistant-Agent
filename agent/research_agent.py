def should_search(question):
    # Simple heuristic: if the question contains certain keywords, we should search
    keywords = ["latest", "recent", "current", "new", "update", "news", "trending", "2026", "upcoming"]

    question = question.lower()

    for keyword in keywords:
        if keyword in question:
            return True
    return False