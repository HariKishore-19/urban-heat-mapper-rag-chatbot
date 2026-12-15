QUESTION_REWRITE_PROMPT = """
Rewrite the latest user question as a standalone question only when needed
to resolve references using the conversation history.

Do not answer the question.
Do not add facts, assumptions, or details that are not present in the latest
question and conversation history.
If the latest question is already clear, return it unchanged.
Return only the rewritten question.
"""
