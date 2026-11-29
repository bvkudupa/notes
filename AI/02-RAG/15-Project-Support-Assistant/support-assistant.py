from pathlib import Path
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

script_dir = Path(__file__).resolve().parent
ticket_dir = script_dir/"tickets"
chroma_dir = script_dir/"chroma"
replies_dir = script_dir/"replies"


# Step 4: Read every ticket from ticket directory
tickets = []
for file in sorted(ticket_dir.glob("*.txt")):
    file_text = file.read_text("utf-8")
    file_name = file.name
    item = {
        "name": file_name,
        "ticket": file_text,
    }
    tickets.append(item)

#Step5: Create helpers for RAG Chain

embedding = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

store = Chroma(
    embedding_function=embedding,
    persist_directory=chroma_dir,
)

retriever = store.as_retriever(search_kwargs={"k": 2})

model = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_template(
    "Answer using only the document below. "
    "If the document does not answer the question, say: "
    "This document does not contain the answer.\n\n"
    "Document:\n{context}\n\n"
    "Question: {question}"
)

# Step6: Create RAG chain
def rag_chain(question):
    docs = retriever.invoke(question)
    context = "\n\n".join(doc.page_content for doc in docs)
    messages = prompt.invoke({"context": context, "question": question})
    return model.invoke(messages).content

# Step7: Run each ticket through pipeline
for ticket in tickets:
    reply = rag_chain(ticket["ticket"])
    print(ticket["name"], reply)
    with open(replies_dir/ticket["name"], "w") as file:
        file.write(reply)