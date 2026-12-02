import json, urllib.request, os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()
script_dir = Path(__file__).resolve().parent
body = json.dumps({
    "model": "gpt-4o-mini",
    "messages": [{"role": "user", "content": "Summarize this log: " + open(script_dir/"log.txt").read()}],
}).encode()
req = urllib.request.Request(
    os.environ["OPENAI_BASE_URL"] + "/chat/completions",
    data=body,
    headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
             "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as response:
        print("HTTP status:", response.status)
        resp = response.read().decode()
except urllib.error.HTTPError as e:
    print("HTTP error:", e.code, e.reason)
    resp = e.read().decode()

print("Response body:", repr(resp[:500]))
open(script_dir/"limit-error.json", "w").write(resp)
print(resp[:500])