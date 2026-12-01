import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com"
MODEL_NAME = "deepseek-flash"
client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=BASE_URL)


def ask_deepseek(question):
    message = [{"role": "user", "content": question}]
    response = client.chat.completions.create(model=MODEL_NAME, messages=message)
    return response.choices[0].message.content


if __name__ == "__main__":
    print(ask_deepseek("介绍一下你自己"))