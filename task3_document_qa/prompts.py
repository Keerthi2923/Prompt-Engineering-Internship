
def prompt_variation_1(document, question):
    return f"""
You are a document question-answering assistant.

Answer the user's question using only the information
available in the document.

Document:
{document}

Question:
{question}

Instructions:
- Use only the given document.
- Do not invent or assume information.
- If the answer is unavailable, say:
  "The document does not contain this information."
- Give clear and simple answers.

Answer:
"""


def prompt_variation_2(document, question):
    return f"""
Act as a careful document analysis assistant.

Read the document and answer the question based
strictly on its content.

Document:
{document}

Question:
{question}

Rules:
- Provide an accurate and relevant answer.
- Do not use outside knowledge.
- Do not create unsupported facts.
- If the document does not provide the answer,
  clearly mention that.

Answer:
"""


def prompt_variation_3(document, question):
    return f"""
You are an AI research assistant.

Analyze the following document and respond to
the user's question.

Document:
{document}

Question:
{question}

Requirements:
1. Identify the relevant information.
2. Answer in simple English.
3. Keep the response concise.
4. Use only document evidence.
5. Mention when the information is missing.

Answer:
"""
