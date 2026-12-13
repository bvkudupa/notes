import os
from pathlib import Path

scr_dir = Path(__file__).resolve().parent
sys_prompt = open(scr_dir / "system-prompt.txt", "r", encoding="utf-8").read()

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

openai_client = OpenAI()

resp = openai_client.chat.completions.create(
    model="gpt-5.4",
    messages=[
        {
            "role": "system", "content": sys_prompt
        },
        {
            "role": "user", "content":"Can you give me a good recipe for pasta carbonara?"
        }
    ]
)

print(resp.choices[0].message.content)