from pathlib import Path

scr_dir = Path(__file__).resolve().parent

from dotenv import load_dotenv 
load_dotenv()
from openai import OpenAI

sys_prompt = open(scr_dir / "tagger.txt", "r", encoding="utf-8").read()

client = OpenAI()

print(client.chat.completions.create(model="gpt-5.5", messages=[{"role": "system", "content": sys_prompt}, {"role": "user", "content":"I m not able to login to your website"}]).choices[0].message.content)