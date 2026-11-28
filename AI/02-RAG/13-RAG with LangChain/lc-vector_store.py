import json
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

load_dotenv()

# from openai import embeddings 

lesson_dir = Path(__file__).resolve().parent

with open(lesson_dir/"lc-chunks.json", "r") as f:
    chunks = json.load(f)

# print(chunks)

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# print(embeddings)

store = Chroma.from_texts(
    embedding=embeddings,
    texts=chunks,
    persist_directory=lesson_dir/"lc-store",
    )

# # print(store)

retreiver = store.as_retriever(search_kwargs={"k": 2})

# # print(retreiver)

results = retreiver.invoke("How does a new release reach the users?")
json_array = []
for doc in results:
    json_array.append(doc.page_content)

print(json_array)