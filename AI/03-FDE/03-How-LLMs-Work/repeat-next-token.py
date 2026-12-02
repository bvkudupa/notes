import os
from random import choices
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.environ.get("GEMINI_BASE_URL"),
    api_key=os.environ.get("GEMINI_API_KEY"),
)

text = "The three most popular Linux distributions are"
for i in range(5):

    prompt = f"Continue this text with the next word only, no punctuation, no other output: {text}"

    response = client.chat.completions.create(
        model="gemini-flash-lite-latest",
        messages=[{"role": "user", "content": prompt}]
    )

    next_word = response.choices[0].message.content
    print(next_word)
    text = " ".join([text, next_word])
    print(text)
