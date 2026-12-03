from pathlib import Path

inc_report = Path(__file__).resolve().parent / "incident_report.txt"
summary_prompt = Path(__file__).resolve().parent / "prompt.txt"

report = open(inc_report).read()
prompt = open(summary_prompt).read()

print(report)
print()
print(prompt)

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "system", "content": prompt},
              {"role": "user", "content": report}]
)

print(resp.choices[0].message.content)