def prompt_variation_1(resume_text):
    return f"""
You are an AI resume information extraction assistant.

Read the resume carefully and extract the following information:

1. Candidate name
2. Technical skills
3. Work experience
4. Education details

Resume:
{resume_text}

Rules:
- Extract only information available in the resume.
- Do not invent missing information.
- Use "Not Provided" when information is unavailable.
- Do not guess experience or qualifications.
- Ignore personal characteristics unrelated to job requirements.

Return the result in valid JSON format:

{{
    "name": "",
    "skills": [],
    "experience": "",
    "education": ""
}}
"""


def prompt_variation_2(resume_text):
    return f"""
Act as a professional resume analysis assistant.

Analyze the following resume and identify the candidate's
important professional information.

Resume:
{resume_text}

Instructions:
- Identify the candidate's name.
- List technical skills mentioned in the resume.
- Summarize relevant work experience.
- Extract educational qualifications.
- Do not assume or create information.
- Use "Not Provided" for missing details.
- Ignore personal characteristics unrelated to job requirements.

Return only valid JSON:

{{
    "name": "",
    "skills": [],
    "experience": "",
    "education": ""
}}
"""


def prompt_variation_3(resume_text, job_requirements):
    return f"""
You are an AI resume screening assistant.

Your task is to evaluate how well a resume matches the
given job requirements.

Resume:
{resume_text}

Job Requirements:
{job_requirements}

Instructions:
1. Extract the candidate's name.
2. Identify technical skills.
3. Summarize relevant experience.
4. Extract education details.
5. Compare the candidate's skills with the job requirements.
6. Identify matching skills and missing required skills.
7. Give a match score from 0 to 100 based only on
   job-related evidence.
8. Explain the score briefly.

Important rules:
- Do not invent qualifications or experience.
- Do not assume skills that are not mentioned.
- Do not use age, gender, religion, race, or other
  personal characteristics in scoring.
- Missing information must not be treated as proof
  that the candidate lacks a qualification.
- Keep the evaluation objective and evidence-based.

Return only valid JSON:

{{
    "name": "",
    "skills": [],
    "experience": "",
    "education": "",
    "matching_skills": [],
    "missing_skills": [],
    "match_score": 0,
    "reason": ""
}}
"""
