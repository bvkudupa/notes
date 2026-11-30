import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"], base_url=os.environ["GEMINI_BASE_URL"]
)
# for m in client.models.list():
#     print(m.id)

for m in client.models.list():
    if "gemini" in m.id and not any(x in m.id for x in ["embedding", "live", "tts", "audio", "robotics", "transcribe"]):
        print(m.id)