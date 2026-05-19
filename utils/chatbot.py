def ask_document(context, question):
    if not context:
        return "No document uploaded"

    # simple search-based answer
    if question.lower() in context.lower():
        return "Answer found in document"
    else:
        return "Answer not found, try another question"