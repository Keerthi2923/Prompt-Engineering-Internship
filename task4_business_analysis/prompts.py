
def direct_answer_prompt(scenario, data_summary=""):
    return f"""
You are a business analyst.

Analyze the following business problem and provide
a direct answer.

Business Scenario:
{scenario}

Available Business Data:
{data_summary if data_summary else "No additional business data provided."}

Instructions:
- Identify possible causes of the problem.
- Suggest the information needed to investigate it.
- Recommend practical next steps.
- Do not invent facts or statistics.
- Clearly mention when information is unavailable.
- Separate confirmed facts from possible explanations.
- Keep the answer simple and concise.

Answer:
"""


def structured_analysis_prompt(scenario, data_summary=""):
    return f"""
You are an experienced business analysis assistant.

Analyze the business problem systematically.

Business Scenario:
{scenario}

Available Business Data:
{data_summary if data_summary else "No additional business data provided."}

Follow this structure:

1. Hypotheses:
- List possible causes of the problem.
- Prioritize the most relevant hypotheses.
- Explain briefly why each cause may be possible.
- Clearly identify assumptions.

2. Data Needed:
- Mention the specific information required
  to investigate each hypothesis.
- Explain how the data can help confirm or reject it.

3. Recommended Next Steps:
- Provide practical steps in priority order.
- Suggest how to monitor the results.

Rules:
- Use only the available information.
- Do not invent facts, numbers, or business results.
- Do not present assumptions as confirmed facts.
- If data is missing, clearly mention it.
- Provide a short, evidence-based explanation
  for each recommendation.
- Use simple and professional language.

Structured Analysis:
"""
