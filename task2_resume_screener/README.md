# Task 2 – AI Resume Screener

## Project Description
The AI Resume Screener is a Python-based application that analyzes resumes and evaluates how well candidates match given job requirements using the Groq API.

It extracts candidate information, identifies matching and missing skills, and generates a match score.

## Features
- Extracts candidate name, technical skills, experience, and education.
- Uses three different prompt variations.
- Compares resume information with job requirements.
- Identifies matching and missing skills.
- Generates an AI-based match score.
- Validates JSON responses.
- Processes multiple resume files.
- Saves individual JSON results and a CSV summary.

## Technologies Used
- Python
- Groq API
- Pandas
- Python-dotenv
- JSON

## Project Structure
```text
task2_resume_screener/
├── main.py
├── prompts.py
├── README.md
├── resumes/
│   ├── resume1.txt
│   └── resume2.txt
└── output/
```

## How to Run

1. Install the required packages:
   `pip install groq python-dotenv pandas`

2. Configure your Groq API key in the root `.env` file.

3. Place sample resume text files inside the `resumes` folder.

4. Run the application:
   `python task2_resume_screener/main.py`

5. Enter the job requirements when prompted.

## Output
The application generates:
- Individual JSON files for each processed resume.
- A CSV file containing the screening summary.

All generated files are saved in the `output` folder.

## Note
Match scores are AI-generated estimates based on the supplied job requirements. They should not be treated as verified hiring decisions. Only fictional sample resumes are included for testing.