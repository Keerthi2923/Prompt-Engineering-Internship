# Task 3: Document Q&A System

## Overview
This project is a document-based Question Answering system built using Python and Groq AI. It allows users to ask questions about text documents and receive answers based only on the available document content.

## Features
- Loads `.txt` and `.md` documents.
- Splits documents into manageable chunks.
- Uses keyword matching to retrieve relevant chunks.
- Sends relevant document sections to the AI model.
- Generates answers using three prompt variations.
- Displays relevant source chunks alongside answers.
- Responds with "Not found in document" when information is unavailable.
- Logs questions, answers, source chunks, and errors.

## Technologies Used
- Python
- Groq API
- Python-dotenv
- Logging

## Project Structure
```text
task3_document_qa/
├── documents/
│   └── ai_basics.txt
├── logs/
│   └── document_qa.log
├── main.py
├── prompts.py
└── README.md
```

## How to Run

1. Install the required packages:
   `pip install -r requirements.txt`

2. Add your Groq API key to the root `.env` file:
   `GROQ_API_KEY=your_api_key`

3. Run the application from the project root:
   `python task3_document_qa/main.py`

4. Select a document and enter your question.

## Example Questions
- What is Machine Learning?
- Which programming language is mentioned in the document?
- Who invented Artificial Intelligence?

## Output
The system displays:
- Retrieved source chunks.
- Answers from three prompt variations.
- A not-found response when the document does not contain the requested information.

## Conclusion
This project demonstrates document loading, text chunking, keyword-based retrieval, prompt engineering, context-based question answering, and logging using Python and Groq AI.