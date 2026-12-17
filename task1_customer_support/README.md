# Task 1 – Customer Support Reply Generator

## Project Overview
This project is a Python-based AI Customer Support Reply Generator. It uses prompt engineering and the Groq API to generate helpful responses to customer complaints.

## Features
- Generates customer support replies using AI.
- Supports three tones: Formal, Friendly, and Apologetic.
- Uses three different prompt variations.
- Generates a confidence flag.
- Identifies cases requiring human review.
- Logs customer messages, prompts, responses, and errors.
- Handles empty inputs and invalid tone selections.

## Technologies Used
- Python
- Groq API
- Python-dotenv
- Logging
- JSON

## Project Structure
```text
task1_customer_support/
├── main.py
├── prompts.py
└── logs/
    └── customer_support.log
```

## How to Run

1. Install the required libraries:
   `pip install groq python-dotenv`

2. Add your Groq API key to the root `.env` file.

3. Run the program from the project root:
   `python task1_customer_support/main.py`

4. Enter a customer complaint and select a response tone.

## Sample Input
`I received my order late and one item is missing. Please help me.`

## Expected Output
The program generates three customer support replies with:
- Customer response
- Confidence flag
- Human review status
- Reason for human review

## Learning Outcome
Learned how to design effective prompts, compare prompt variations, generate structured AI responses, and implement logging and error handling.