import os

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello from 30-days-of-artificial-intelligence!")
    api_key = os.getenv("OPENAI_API_KEY")
    print(api_key)


if __name__ == "__main__":
    main()
