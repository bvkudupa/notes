from pathlib import Path
import shutil
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

script_dir = Path(__file__).resolve().parent
article_dir = script_dir/"kb"
ticket_dir = script_dir/"tickets"
chroma_dir = script_dir/"chroma"

load_dotenv()
# Step 1: Create one big File:
def create_big_file(article_dr):
    big_file = []
    for file in sorted(article_dir.glob("*.md")):
        content = file.read_text("utf-8")
        big_file.append(content)

    return big_file

documents = create_big_file(article_dir)

# Step2: Chunk the big document into chunks
def create_chunks(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 300,
        chunk_overlap = 50,
    )

    # all_chunks = []
    # for document in documents:
    #     chunk = splitter.split_text(document)
    #     all_chunks.extend(chunk)
    # return all_chunks
    return [
        chunk
        for document in documents
        for chunk in splitter.split_text(document)
    ]

chunks = create_chunks(documents=documents)

# Step3: Embed them and put it in Chroma

def embedd_and_store(chunks):
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )
    if chroma_dir.exists():
        shutil.rmtree(chroma_dir)

    store = Chroma.from_texts(
        embedding=embeddings,
        texts=chunks,
        persist_directory=chroma_dir,
    )
    return None 

embedd_and_store(chunks=chunks)


