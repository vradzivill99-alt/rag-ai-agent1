import os
from fastapi import FastAPI
from pydantic import BaseModel
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

# API key
os.environ["OPENAI_API_KEY"] = "OPENAI_API_KEY"

app = FastAPI()

# Sample data
documents = [
    "Our company provides AI automation solutions.",
    "We specialize in RAG systems and AI agents.",
    "We help businesses reduce manual work using AI.",
]

# Embeddings + Vector DB
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_texts(documents, embeddings)

# LLM
llm = ChatOpenAI(model="gpt-4o-mini")

# RAG Chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=vectorstore.as_retriever()
)

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask_question(query: Query):
    result = qa_chain.run(query.question)
    return {"answer": result}
