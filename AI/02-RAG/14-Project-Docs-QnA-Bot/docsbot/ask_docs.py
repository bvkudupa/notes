from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

script_dir = Path(__file__).resolve().parents
project_dir = script_dir[1]
docs_dir = project_dir/"docs"

def read_all_files(data_dir):
    docs = []
    for file in sorted(data_dir.glob("*.md")):
        content = file.read_text(encoding="utf-8")
        docs.append(content)
    return docs
    

documents = read_all_files(docs_dir)

chunk = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overal = 3
)

