# Task 4 – Business Analysis Assistant

## Project Description
The Business Analysis Assistant is a Python-based application that analyzes sales data and generates business insights using the Groq API.

It uses Pandas to calculate sales metrics and AI prompt variations to answer business-related questions.

## Features
- Reads sales data from CSV files.
- Calculates total revenue and quantity sold.
- Analyzes product-wise sales.
- Analyzes region-wise sales.
- Analyzes category-wise revenue.
- Uses three different prompt variations.
- Generates AI-based business insights.
- Handles invalid data and errors.
- Maintains application logs.

## Technologies Used
- Python
- Pandas
- Groq API
- Python-dotenv
- CSV
- Logging

## Project Structure
```text
task4_business_analysis/
├── main.py
├── prompts.py
├── README.md
├── data/
│   └── sales_data.csv
└── logs/
```

## How to Run
1. Install the required packages:
   `pip install groq python-dotenv pandas`

2. Configure the Groq API key in the root `.env` file.

3. Add sales data to the `data` folder.

4. Run:
   `python task4_business_analysis/main.py`

5. Enter business questions to receive AI-generated insights.

## Output
The application displays sales summaries and answers using three prompt variations.

## Note
The application uses sample sales data for demonstration. Business recommendations are AI-generated suggestions based on the available data and should be independently verified.