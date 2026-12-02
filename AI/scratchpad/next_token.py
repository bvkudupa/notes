from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client_openai = OpenAI()
prompt = "Complete this sentence with exactly one word and nothing else: The capital of France is"

response = client_openai.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
)

print(response.model_dump_json(indent=4))
response.model_dump
# print(response.choices[0].message.content)