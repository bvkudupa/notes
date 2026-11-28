import sys
from dotenv import load_dotenv
from pathlib import Path
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate

script_dir = Path(__file__).resolve().parents
project_dir = script_dir[1]
chroma_dir = project_dir/"docsbot"/"chroma"

load_dotenv()

question = sys.argv[1]

embedding_function = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

store = Chroma(
    embedding_function=embedding_function,
    persist_directory=chroma_dir,
)

retriever = store.as_retriever(search_kwargs = {"k": 2})

model = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_template(
    "Answer using only the document below. "
    "If the document does not answer the question, say: "
    "This document does not contain the answer.\n\n"
    "Document:\n{context}\n\n"
    "Question: {question}"
)

def rag_chain(question):
    docs = retriever.invoke(question)
    context = "\n\n".join(doc.page_content for doc in docs)
    messages = prompt.invoke({"context": context, "question": question})
    return model.invoke(messages).content

print(rag_chain(question=question))

