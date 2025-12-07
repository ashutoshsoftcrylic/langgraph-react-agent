from dotenv import load_dotenv
import os

load_dotenv()


if __name__ == "__main__":
    print("Hello from react-agent!")
    print(os.getenv('OPENAI_API_KEY'))
