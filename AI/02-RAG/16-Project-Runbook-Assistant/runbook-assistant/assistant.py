import shutil
import sys
from dotenv import load_dotenv
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

script_dir = Path(__file__).resolve().parent
chroma_dir = script_dir/"chroma"
runbook_dir = script_dir.parent
model_name = "gpt-6-astra-healthcare"

load_dotenv()

def index_and_store(runbook_dir, chroma_dir):
    # Step1: Read runbook:
    runbooks = []
    for file in sorted(runbook_dir.glob("*.md")):
        runbook = file.read_text("utf-8")
        runbooks.append(runbook)

    if not runbooks:
        raise FileNotFoundError(f"No Markdown runbooks found in {runbook_dir}")

    runbook = "\n\n".join(runbooks)

    print("runbook processed and ready to be chunked")

    # Step2: Chunk runbook based on chunk_size 300 and overlap 50

    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 300,
        chunk_overlap = 50,
    )

    chunks = splitter.split_text(runbook)
    print("Chunks are ready to be embedded...")

    # Step3: Embed and store in Chroma

    embedding = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    if chroma_dir.exists():
        shutil.rmtree(chroma_dir)

    store = Chroma.from_texts(
        embedding=embedding,
        texts=chunks,
        persist_directory=chroma_dir,
    )
    print("chunks are embedded and stored inside chroma vector DB")
    return None

if len(sys.argv) < 2:
    raise SystemExit('Usage: python assistant.py --index | "your question"')

if sys.argv[1] == "--index":
    index_and_store(runbook_dir=runbook_dir, chroma_dir=chroma_dir)
    raise SystemExit(0)

if not chroma_dir.exists():
    raise FileNotFoundError(
        f"No index found at {chroma_dir}. Run assistant.py --index first."
    )

question = " ".join(sys.argv[1:])

# Helper functions for RAG chain:

embedding_fun = OpenAIEmbeddings(
    model="text-embedding-3-small",
)
store = Chroma(
    embedding_function=embedding_fun,
    persist_directory=chroma_dir
)
retriever = store.as_retriever(search_kwargs = {"k": 2})

chat_model = ChatOpenAI(model=model_name)

prompt = ChatPromptTemplate.from_template(
    "Answer using only the document below. "
    "When the document gives a numeric threshold, compare it with the "
    "value in the question and apply the documented instructions if the "
    "condition is met. Do not say the answer is missing when the document "
    "contains applicable instructions. "
    "If the document doesn't answer the question, say: "
    "This document does not contain the answer for this question.\n\n"
    "Document: \n{context}\n\n" 
    "Question: {question}"
)

def rag_chain(question):
    docs = retriever.invoke(question)
    context = "\n\n".join(doc.page_content for doc in docs)
    print("Retrieved context: ")
    print(context)
    print()
    messages = prompt.invoke({"context": context, "question": question})
    return chat_model.invoke(messages).content

print(rag_chain(question=question))