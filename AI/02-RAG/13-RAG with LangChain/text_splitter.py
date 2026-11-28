from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
import json

lesson_dir = Path(__file__).resolve().parent
with open(lesson_dir/"handbook.txt", "r") as f:
    text = f.read()

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 50,
)

chunks = splitter.split_text(text)
json_array = []
for i, chunk in enumerate(chunks):
    # print(f"--- chunk {i} ({len(chunk)} chars)")
    # print(chunk)
    # print()
    json_array.append(chunk)

print(json.dumps(json_array, indent=4))