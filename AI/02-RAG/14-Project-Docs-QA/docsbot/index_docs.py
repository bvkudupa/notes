import shutil
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from dotenv import load_dotenv

load_dotenv()

script_dir = Path(__file__).resolve().parents
project_dir = script_dir[1]
docs_dir = project_dir/"docs"
chroma_dir = project_dir/"docsbot"/"chroma"

# Step 1: Combine all *.md files and create a big list
def read_all_files(data_dir):
    docs = []
    for file in sorted(data_dir.glob("*.md")):
        content = file.read_text(encoding="utf-8")
        docs.append(content)
    return docs
    

documents = read_all_files(docs_dir)


# Step 2: Chunk the documents
def chunk_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 50,
    )
    all_chunks = []
    for doc in docs:
        chunks = splitter.split_text(doc)
        all_chunks.extend(chunks)

    return all_chunks

chunks = chunk_documents(docs=documents)

print(chunks)
print()
print(f"Length of documents: {len(documents)}")
print(f"Length of chunks is {len(chunks)}")


# Step 3: Embedding the chunks and store them in vector DB
def embed_and_store(chunks):
    embedding_function = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )
    
    # Below cleanup is to ensure no duplicates after re-run
    if chroma_dir.exists():
        shutil.rmtree(chroma_dir)

    store = Chroma.from_texts(
        embedding=embedding_function,
        texts=chunks,
        persist_directory=chroma_dir
    )
    return None

print("Converting Chunks to Embeddings and storing them to Chroma DB\n")
embed_and_store(chunks=chunks)
