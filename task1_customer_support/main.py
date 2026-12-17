import os
import json
import logging
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq
from prompts import (
    prompt_variation_1,
    prompt_variation_2,
    prompt_variation_3
)

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("groq").setLevel(logging.WARNING)

logging.basicConfig(
    filename=str(LOG_DIR / "customer_support.log"),
    level=logging.INFO,
    format="%(message)s"
)


def generate_reply(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


def main():
    customer_message = input("Enter customer message: ").strip()

    if not customer_message:
        print("Customer message cannot be empty.")
        return

    print("\nChoose a tone:")
    print("1. Formal")
    print("2. Friendly")
    print("3. Apologetic")

    choice = input("Enter your choice (1-3): ").strip()

    tones = {
        "1": "formal",
        "2": "friendly",
        "3": "apologetic"
    }

    if choice not in tones:
        print("Invalid choice. Please select 1, 2, or 3.")
        return

    tone = tones[choice]

    prompts = [
        prompt_variation_1(customer_message, tone),
        prompt_variation_2(customer_message, tone),
        prompt_variation_3(customer_message, tone)
    ]

    for index, prompt in enumerate(prompts, start=1):
        print(f"\n--- Prompt Variation {index} ---")

        try:
            reply = generate_reply(prompt)
            print(reply)

            log_data = {
                "timestamp": datetime.now().isoformat(),
                "variation": index,
                "customer_message": customer_message,
                "tone": tone,
                "prompt": prompt,
                "response": reply
            }

            logging.info(json.dumps(log_data, ensure_ascii=False))

        except Exception as error:
            print("Error generating reply:", error)

            logging.error(
                json.dumps({
                    "timestamp": datetime.now().isoformat(),
                    "variation": index,
                    "error": str(error)
                })
            )


if __name__ == "__main__":
    main()
