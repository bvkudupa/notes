from pathlib import Path

lesson_folder = Path(__file__).resolve().parent
sys_prompt = lesson_folder / "tag-prompt.txt"
user_prompt = lesson_folder / "message.txt"

report = open(user_prompt).read()
prompt = open(sys_prompt).read()

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

resp = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "system", "content": prompt},
              {"role": "user", "content": report}]
)

print(resp.choices[0].message.content)
