import os

import langchain
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import OpenAI

load_dotenv()


def main():
    print("Hello from 30-days-of-artificial-intelligence!")
    api_key = os.getenv("OPENAI_API_KEY")


if __name__ == "__main__":
    main()
