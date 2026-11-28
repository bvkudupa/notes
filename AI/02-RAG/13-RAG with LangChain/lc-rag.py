from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

lesson_dir = Path(__file__).resolve().parent

embedding = OpenAIEmbeddings(model="text-embedding-3-small")

store = Chroma(
    embedding_function= embedding,
    persist_directory=lesson_dir/"lc-store",
)


retriever = store.as_retriever(search_kwargs = {"k": 4})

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

questions = [
    ("rollout.txt", "How does a release roll out to production traffic?"),
    ("oncall.txt", "Who is on call this week?"),
]

answers_dir = lesson_dir/"lc-answers"
answers_dir.mkdir(exist_ok=True)

for filename, question in questions:
    answer = rag_chain(question)
    (answers_dir/filename).write_text(answer + "\n", encoding="utf-8")
    print(answer)