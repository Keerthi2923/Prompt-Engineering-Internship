
import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_DIR = BASE_DIR / "documents"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR.parent / ".env")

logging.basicConfig(
    filename=LOG_DIR / "document_qa.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file.")

client = Groq(api_key=api_key)

from prompts import (
    prompt_variation_1,
    prompt_variation_2,
    prompt_variation_3
)


def load_documents():
    documents = {}

    for file_path in DOCUMENT_DIR.glob("*"):
        if file_path.suffix.lower() in [".txt", ".md"]:
            try:
                documents[file_path.name] = file_path.read_text(
                    encoding="utf-8"
                )
            except OSError as error:
                print(f"Could not read {file_path.name}: {error}")

    return documents


def split_into_chunks(document, chunk_size=120):
    words = document.split()
    chunks = []

    for index in range(0, len(words), chunk_size):
        chunk = " ".join(words[index:index + chunk_size])
        chunks.append(chunk)

    return chunks


def retrieve_relevant_chunks(question, chunks, top_k=3):
    question_words = {
        word.lower().strip(".,?!:;()[]")
        for word in question.split()
        if len(word) > 2
    }

    scored_chunks = []

    for chunk in chunks:
        chunk_words = {
            word.lower().strip(".,?!:;()[]")
            for word in chunk.split()
        }

        score = len(question_words.intersection(chunk_words))

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(key=lambda item: item[0], reverse=True)

    return [chunk for score, chunk in scored_chunks[:top_k]]


def get_answer(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()


def main():
    documents = load_documents()

    if not documents:
        print("No .txt or .md documents found in the documents folder.")
        return

    print("\n--- Document Q&A System ---")
    print("\nAvailable Documents:")

    document_names = list(documents.keys())

    for index, name in enumerate(document_names, start=1):
        print(f"{index}. {name}")

    try:
        choice = int(input("\nSelect a document: "))

        if choice < 1 or choice > len(document_names):
            print("Invalid document selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    selected_name = document_names[choice - 1]
    selected_document = documents[selected_name]

    chunks = split_into_chunks(selected_document)

    print(f"\nDocument loaded: {selected_name}")
    print(f"Total document chunks: {len(chunks)}")

    while True:
        question = input("\nEnter your question (or type 'exit'): ").strip()

        if question.lower() == "exit":
            print("Exiting Document Q&A System.")
            break

        if not question:
            print("Please enter a question.")
            continue

        relevant_chunks = retrieve_relevant_chunks(question, chunks)

        if not relevant_chunks:
            answer = "Not found in document."
            print("\nAnswer:", answer)
            logging.info(
                "Document: %s | Question: %s | Answer: %s",
                selected_name, question, answer
            )
            continue

        print("\n--- Relevant Source Chunks ---")

        for index, chunk in enumerate(relevant_chunks, start=1):
            print(f"\nSource Chunk {index}:\n{chunk}")

        prompt_functions = [
            prompt_variation_1,
            prompt_variation_2,
            prompt_variation_3
        ]

        for index, prompt_function in enumerate(prompt_functions, start=1):
            try:
                prompt = prompt_function(question, relevant_chunks)
                answer = get_answer(prompt)

                print(f"\n--- Prompt Variation {index} ---")
                print("Answer:", answer)

                logging.info(
                    "Document: %s | Question: %s | Variation: %s | "
                    "Source Chunks: %s | Answer: %s",
                    selected_name,
                    question,
                    index,
                    relevant_chunks,
                    answer
                )

            except Exception as error:
                print(f"\nError in variation {index}: {error}")
                logging.error(
                    "Document: %s | Question: %s | Variation: %s | Error: %s",
                    selected_name, question, index, error
                )


if __name__ == "__main__":
    main()
