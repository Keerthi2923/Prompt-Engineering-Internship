# Task 3 – Document Question Answering Assistant

## Project Description
The Document QA Assistant is a Python-based application that answers user questions using information from text documents.

It uses the Groq API and different prompt variations to generate accurate and document-based answers.

## Features
- Reads text documents.
- Allows users to select a document.
- Accepts questions from users.
- Uses three different prompt variations.
- Generates answers using the Groq API.
- Avoids unsupported information.
- Handles questions with missing answers.
- Maintains application logs.

## Technologies Used
- Python
- Groq API
- Python-dotenv
- Logging

## Project Structure
```text
task3_document_qa/
├── main.py
├── prompts.py
├── README.md
├── documents/
│   └── ai_basics.txt
└── logs/
```

## How to Run
1. Install the required packages:
   `pip install groq python-dotenv`
2. Configure your Groq API key in the root `.env` file.
3. Add text documents inside the `documents` folder.
4. Run:
   `python task3_document_qa/main.py`
5. Select a document and enter your questions.

## Output
The assistant generates answers using three prompt variations and records application activity in the logs folder.

## Note
The assistant is designed to answer using the selected document. Always verify important information against the original document.