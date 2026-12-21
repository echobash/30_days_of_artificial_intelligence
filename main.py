import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL")


if __name__ == "__main__":
    main()
