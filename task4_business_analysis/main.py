
import os
import logging
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from groq import Groq

from prompts import (
    direct_answer_prompt,
    structured_analysis_prompt
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)

logging.basicConfig(
    filename=LOG_DIR / "business_analysis.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_sales_data():
    file_path = DATA_DIR / "sales_data.csv"

    if not file_path.exists():
        raise FileNotFoundError("Sales data file not found.")

    dataframe = pd.read_csv(file_path)

    required_columns = [
        "Date",
        "Product",
        "Category",
        "Quantity",
        "Unit_Price",
        "Region"
    ]

    for column in required_columns:
        if column not in dataframe.columns:
            raise ValueError(f"Missing column: {column}")

    if dataframe.empty:
        raise ValueError("Sales data is empty.")

    dataframe["Quantity"] = pd.to_numeric(
        dataframe["Quantity"],
        errors="raise"
    )

    dataframe["Unit_Price"] = pd.to_numeric(
        dataframe["Unit_Price"],
        errors="raise"
    )

    if (dataframe["Quantity"] < 0).any():
        raise ValueError("Quantity cannot be negative.")

    if (dataframe["Unit_Price"] < 0).any():
        raise ValueError("Unit price cannot be negative.")

    dataframe["Revenue"] = (
        dataframe["Quantity"] * dataframe["Unit_Price"]
    )

    return dataframe


def generate_data_summary(dataframe):
    total_revenue = dataframe["Revenue"].sum()
    total_quantity = dataframe["Quantity"].sum()

    product_sales = dataframe.groupby(
        "Product"
    )["Revenue"].sum().sort_values(ascending=False)

    region_sales = dataframe.groupby(
        "Region"
    )["Revenue"].sum().sort_values(ascending=False)

    category_sales = dataframe.groupby(
        "Category"
    )["Revenue"].sum().sort_values(ascending=False)

    summary = f"""
Total Revenue: Rs. {total_revenue:,.2f}
Total Quantity Sold: {total_quantity}

Revenue by Product:
{product_sales.to_string()}

Revenue by Region:
{region_sales.to_string()}

Revenue by Category:
{category_sales.to_string()}
"""

    return summary


def generate_response(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()


def assess_structure(response):
    headings = [
        "hypotheses",
        "data needed",
        "recommended next steps"
    ]

    response_lower = response.lower()

    score = sum(
        1 for heading in headings
        if heading in response_lower
    )

    return score


def analyze_scenario(scenario, data_summary=""):
    direct_prompt = direct_answer_prompt(
        scenario,
        data_summary
    )

    structured_prompt = structured_analysis_prompt(
        scenario,
        data_summary
    )

    print("\nGenerating direct analysis...")
    direct_answer = generate_response(direct_prompt)

    print("\nGenerating structured analysis...")
    structured_answer = generate_response(structured_prompt)

    direct_score = assess_structure(direct_answer)
    structured_score = assess_structure(structured_answer)

    print("\n========== DIRECT ANSWER ==========")
    print(direct_answer)

    print("\n========== STRUCTURED ANALYSIS ==========")
    print(structured_answer)

    print("\n========== PROMPT COMPARISON ==========")
    print(f"Direct answer structure coverage: {direct_score}/3")
    print(f"Structured analysis coverage: {structured_score}/3")

    if structured_score > direct_score:
        print("Structured prompting covered more required sections.")
    elif direct_score > structured_score:
        print("Direct prompting covered more required sections.")
    else:
        print("Both approaches covered the same number of required sections.")

    logging.info(
        "Scenario: %s | Direct coverage: %s/3 | Structured coverage: %s/3",
        scenario,
        direct_score,
        structured_score
    )

    logging.info("Direct answer:\n%s", direct_answer)
    logging.info("Structured analysis:\n%s", structured_answer)


def main():
    try:
        dataframe = load_sales_data()
        data_summary = generate_data_summary(dataframe)

        print("\n--- Business Data Summary ---")
        print(data_summary)

        while True:
            print("\n========== BUSINESS SCENARIOS ==========")
            print("1. Sales Drop")
            print("2. Customer Churn Spike")
            print("3. Support Ticket Surge")
            print("4. Custom Business Scenario")
            print("5. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                scenario = (
                    "A business is experiencing a drop in sales. "
                    "Investigate possible causes and suggest "
                    "what information is needed. The available "
                    "CSV contains sample sales records, but does "
                    "not establish a historical sales decline."
                )

                analyze_scenario(scenario, data_summary)

            elif choice == "2":
                scenario = (
                    "A business has noticed a sudden increase "
                    "in customer churn. Identify possible causes, "
                    "the data needed to investigate them, and "
                    "recommended next steps. No customer churn "
                    "dataset is currently available."
                )

                analyze_scenario(scenario)

            elif choice == "3":
                scenario = (
                    "A business is experiencing a sudden increase "
                    "in customer support tickets. Identify possible "
                    "causes, the data needed to investigate them, "
                    "and recommended next steps. No support ticket "
                    "dataset is currently available."
                )

                analyze_scenario(scenario)

            elif choice == "4":
                scenario = input(
                    "\nEnter your business problem: "
                ).strip()

                if not scenario:
                    print("Please enter a business problem.")
                    continue

                analyze_scenario(scenario)

            elif choice == "5":
                print("Business analysis session ended.")
                break

            else:
                print("Invalid choice. Please select 1 to 5.")

    except Exception as error:
        logging.exception("Application error.")
        print("Error:", error)


if __name__ == "__main__":
    main()
