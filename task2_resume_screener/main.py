
import os
import json
import re
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import pandas as pd

from prompts import (
    prompt_variation_1,
    prompt_variation_2,
    prompt_variation_3
)

BASE_DIR = Path(__file__).resolve().parent
RESUME_DIR = BASE_DIR / "resumes"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)


def read_resume(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def generate_response(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


def extract_json(response):
    cleaned_response = response.strip()

    cleaned_response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        cleaned_response,
        flags=re.IGNORECASE
    )

    start = cleaned_response.find("{")
    end = cleaned_response.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No valid JSON object found.")

    return json.loads(cleaned_response[start:end + 1])


def validate_json(data, comparison=False):
    required_fields = [
        "name",
        "skills",
        "experience",
        "education"
    ]

    if comparison:
        required_fields.extend([
            "matching_skills",
            "missing_skills",
            "match_score",
            "reason"
        ])

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    list_fields = ["skills"]

    if comparison:
        list_fields.extend([
            "matching_skills",
            "missing_skills"
        ])

    for field in list_fields:
        if not isinstance(data[field], list):
            raise ValueError(f"{field} must be a list.")

    if comparison:
        score = data["match_score"]

        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise ValueError("Match score must be a number.")

        if not 0 <= score <= 100:
            raise ValueError("Match score must be between 0 and 100.")

    return data


def process_resume(resume_file, job_requirements):
    resume_text = read_resume(resume_file)

    prompt1 = prompt_variation_1(resume_text)
    response1 = generate_response(prompt1)
    data1 = validate_json(extract_json(response1))

    prompt2 = prompt_variation_2(resume_text)
    response2 = generate_response(prompt2)
    data2 = validate_json(extract_json(response2))

    prompt3 = prompt_variation_3(
        resume_text,
        job_requirements
    )

    response3 = generate_response(prompt3)

    comparison_data = validate_json(
        extract_json(response3),
        comparison=True
    )

    result = {
        "name": data1["name"],
        "skills": data1["skills"],
        "experience": data1["experience"],
        "education": data1["education"],
        "matching_skills": comparison_data["matching_skills"],
        "missing_skills": comparison_data["missing_skills"],
        "match_score": comparison_data["match_score"],
        "reason": comparison_data["reason"],
        "resume_file": resume_file.name
    }

    return result


def save_result(data):
    output_file = OUTPUT_DIR / (
        Path(data["resume_file"]).stem + "_result.json"
    )

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def main():
    job_requirements = input(
        "Enter job requirements: "
    ).strip()

    if not job_requirements:
        print("Job requirements cannot be empty.")
        return

    resume_files = sorted(RESUME_DIR.glob("*.txt"))

    if not resume_files:
        print("No resume files found in the resumes folder.")
        return

    results = []

    for resume_file in resume_files:
        print(f"\nProcessing: {resume_file.name}")

        try:
            result = process_resume(
                resume_file,
                job_requirements
            )

            results.append(result)
            save_result(result)

            print("Resume processed successfully.")

        except (ValueError, json.JSONDecodeError) as error:
            print("Invalid resume analysis:", error)

        except Exception as error:
            print("Error processing resume:", error)

    if results:
        dataframe = pd.DataFrame(results)

        summary = dataframe[
            ["name", "skills", "experience", "match_score"]
        ]

        print("\n--- Resume Screening Summary ---")
        print(summary.to_string(index=False))

        summary.to_csv(
            OUTPUT_DIR / "screening_summary.csv",
            index=False
        )

        print("\nResults saved in the output folder.")

    else:
        print("\nNo resumes were processed successfully.")


if __name__ == "__main__":
    main()
