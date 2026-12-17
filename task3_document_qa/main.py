
import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

from prompts import (
    prompt_variation_1,
    prompt_variation_2,
    prompt_variation_3
)

BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_DIR = BASE_DIR / "documents"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)

logging.basicConfig(
    filename=LOG_DIR / "document_qa.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def read_document(file_path):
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

    return response.choices[0].message.content.strip()


def answer_question(document, question):
    prompts = [
        prompt_variation_1,
        prompt_variation_2,
        prompt_variation_3
    ]

    answers = []

    for index, prompt_function in enumerate(prompts, start=1):
        prompt = prompt_function(document, question)
        answer = generate_response(prompt)

        answers.append(answer)

        logging.info(
            "Prompt Variation %s completed for question: %s",
            index,
            question
        )

    return answers


def main():
    documents = sorted(DOCUMENT_DIR.glob("*.txt"))

    if not documents:
        print("No text documents found.")
        return

    print("\nAvailable Documents:")

    for index, document in enumerate(documents, start=1):
        print(f"{index}. {document.name}")

    try:
        choice = int(input("\nChoose a document: "))

        if choice < 1 or choice > len(documents):
            print("Invalid document selection.")
            return

        selected_document = documents[choice - 1]
        document_text = read_document(selected_document)

        if not document_text.strip():
            print("The selected document is empty.")
            return

        print(f"\nSelected: {selected_document.name}")

        while True:
            question = input(
                "\nEnter your question (or type 'exit'): "
            ).strip()

            if question.lower() == "exit":
                print("Document QA session ended.")
                break

            if not question:
                print("Please enter a question.")
                continue

            print("\nGenerating answers...")

            try:
                answers = answer_question(
                    document_text,
                    question
                )

                for index, answer in enumerate(answers, start=1):
                    print(f"\n--- Prompt Variation {index} ---")
                    print(answer)

            except Exception as error:
                logging.exception("Question answering failed.")
                print("Error generating answer:", error)

    except ValueError:
        print("Please enter a valid number.")

    except Exception as error:
        logging.exception("Application error.")
        print("Error:", error)


if __name__ == "__main__":
    main()
