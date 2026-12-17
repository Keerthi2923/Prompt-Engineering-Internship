# Task 4 - Business Analysis Using Prompt Engineering

## Project Overview

This project uses Prompt Engineering and Generative AI to analyze business problems, identify possible causes, determine the data required for investigation, and recommend practical next steps.

It uses Python, Pandas, and the Groq API to generate business insights.

## Features

- Loads and analyzes sales data from a CSV file.
- Calculates total revenue and quantity sold.
- Generates revenue summaries by product, region, and category.
- Supports multiple business scenarios.
- Compares direct-answer prompting with structured prompting.
- Identifies possible business problems and hypotheses.
- Lists the data needed for investigation.
- Recommends practical next steps.
- Logs generated responses and comparison results.
- Handles missing data and application errors.

## Supported Business Scenarios

1. Sales Drop
2. Customer Churn Spike
3. Support Ticket Surge
4. Custom Business Scenario

## Prompt Engineering Approaches

### 1. Direct Answer Prompting

Generates a direct business analysis with possible causes, required information, and recommended actions.

### 2. Structured Analysis Prompting

Organizes the analysis into three sections:

- Hypotheses
- Data Needed
- Recommended Next Steps

## Prompt Comparison

Both prompting approaches are tested using the same business scenario.

The application compares their coverage of the three required sections and displays a structure coverage score out of 3.

## Technologies Used

- Python
- Pandas
- Groq API
- Large Language Model (LLM)
- CSV
- Python Logging

## Project Structure

```text
task4_business_analysis/
│
├── data/
│   └── sales_data.csv
│
├── logs/
│
├── main.py
├── prompts.py
└── README.md
```

## How to Run

1. Install the required packages:

```bash
pip install -r requirements.txt
```

2. Add the Groq API key to the root `.env` file:

```text
GROQ_API_KEY=your_api_key
```

3. Run the application from the project root:

```bash
python task4_business_analysis/main.py
```

4. Select a business scenario from the menu and view the generated analysis.

## Output

The application displays:

- Business data summary
- Direct answer analysis
- Structured business analysis
- Prompt comparison scores

Generated responses and comparison results are recorded in the logs folder.

## Conclusion

This project demonstrates how different prompting techniques can support structured business problem analysis. It helps identify possible causes, determine missing information, and recommend practical next steps using Generative AI.
