
def prompt_variation_1(question, relevant_chunks):
    context = "\n\n".join(relevant_chunks)

    return f"""
You are a document question-answering assistant.

Answer the question using only the information in the provided document sections.
Do not use outside knowledge or make up information.
If the answer is unavailable, respond with exactly:
Not found in document.

Document sections:
{context}

Question: {question}

Answer:
"""


def prompt_variation_2(question, relevant_chunks):
    context = "\n\n".join(relevant_chunks)

    return f"""
Read the document sections carefully and answer the user's question.

Rules:
1. Use only the provided document sections.
2. Give a clear and simple answer.
3. Do not assume or invent missing information.
4. If the information is not available, say:
Not found in document.

Document sections:
{context}

User question: {question}

Answer:
"""


def prompt_variation_3(question, relevant_chunks):
    context = "\n\n".join(relevant_chunks)

    return f"""
You are a careful document analysis assistant.

Find the answer to the question from the given document sections.

Requirements:
- Keep the answer relevant to the question.
- Use only the supplied information.
- Do not add external facts.
- If the document does not contain the answer, respond:
Not found in document.

Document sections:
{context}

Question: {question}

Final answer:
"""
