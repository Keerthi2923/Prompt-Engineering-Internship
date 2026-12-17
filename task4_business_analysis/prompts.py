def prompt_variation_1(data_summary, question):
    return f"""
You are a professional business data analyst.

Analyze the following sales data summary and answer
the user's question.

Sales Data Summary:
{data_summary}

Question:
{question}

Instructions:
- Use only the provided data.
- Identify important business trends.
- Explain findings in simple English.
- Do not invent numbers or facts.
- If information is unavailable, mention it clearly.

Answer:
"""


def prompt_variation_2(data_summary, question):
    return f"""
Act as a business intelligence assistant.

Study the sales information and provide useful
business insights based on the available data.

Sales Data Summary:
{data_summary}

Question:
{question}

Requirements:
- Analyze sales performance.
- Identify high-performing products and regions
  when the data supports it.
- Explain patterns using available figures.
- Avoid unsupported assumptions.
- Keep the answer clear and concise.

Answer:
"""


def prompt_variation_3(data_summary, question):
    return f"""
You are an AI business analysis assistant.

Evaluate the following business data and respond
to the user's question.

Sales Data Summary:
{data_summary}

Question:
{question}

Rules:
1. Provide evidence-based insights.
2. Mention relevant numerical information.
3. Identify possible business improvements only
   when supported by the data.
4. Do not create missing information.
5. Use simple and professional language.

Answer:
"""
