def summarize_text(text):
    if not text:
        return "No text to summarize"

    # simple summary (first few lines)
    return text[:300]