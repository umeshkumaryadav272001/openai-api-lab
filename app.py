from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Bye!")
        break

    response = client.responses.create(
        model="gpt-5.6-luna",
        input=question
    )

    print("AI:", response.output_text)