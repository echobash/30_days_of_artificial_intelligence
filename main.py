import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def main():
    print("Hello from 30-days-of-artificial-intelligence!")
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL")
    print(f"API Key: {api_key}")
    print(f"Model: {model}")



if __name__ == "__main__":
    main()
