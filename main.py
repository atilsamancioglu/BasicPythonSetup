import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def run_program():
    print(OPENAI_API_KEY)

    # API client'i başlat
    client = OpenAI(api_key=OPENAI_API_KEY)

    # Basit bir istek gönder
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Merhaba! Bana kısa bir Python şakası yapar mısın?"}
        ]
    )

    # Yanıtı yazdır
    print(response.choices[0].message["content"])


if __name__ == "__main__":
    run_program()
