import os
import logging
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

from prompts import (
    prompt_variation_1,
    prompt_variation_2,
    prompt_variation_3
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


def analyze_business(data_summary, question):
    prompts = [
        prompt_variation_1,
        prompt_variation_2,
        prompt_variation_3
    ]

    answers = []

    for index, prompt_function in enumerate(prompts, start=1):
        prompt = prompt_function(data_summary, question)
        answer = generate_response(prompt)

        answers.append(answer)

        logging.info(
            "Prompt Variation %s completed for question: %s",
            index,
            question
        )

    return answers


def main():
    try:
        dataframe = load_sales_data()
        data_summary = generate_data_summary(dataframe)

        print("\n--- Business Data Summary ---")
        print(data_summary)

        while True:
            question = input(
                "\nAsk a business question (or type 'exit'): "
            ).strip()

            if question.lower() == "exit":
                print("Business analysis session ended.")
                break

            if not question:
                print("Please enter a question.")
                continue

            try:
                answers = analyze_business(
                    data_summary,
                    question
                )

                for index, answer in enumerate(answers, start=1):
                    print(f"\n--- Prompt Variation {index} ---")
                    print(answer)

            except Exception as error:
                logging.exception("Business analysis failed.")
                print("Error generating analysis:", error)

    except Exception as error:
        logging.exception("Application error.")
        print("Error:", error)


if __name__ == "__main__":
    main()
