import os
from langchain_community.chat_models import ChatOllama  # <-- Import local LLM
from langchain_community.embeddings import OllamaEmbeddings  # <-- Import local embeddings
from langchain_chroma import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate

# --- Initialize local models ---
print("Initializing Ollama models...")
print("If this hangs, make sure Ollama is running.")
llm = ChatOllama(model='llama3:8b')
embeddings = OllamaEmbeddings(model='nomic-embed-text')
# -------------------------------

vector_db = Chroma(
    persist_directory='./rag_system/vector_db', 
    embedding_function=embeddings
)
retriever = vector_db.as_retriever(search_kwargs={"k": 4})

rag_chain = RetrievalQA.from_chain_type(
    llm=llm, 
    retriever=retriever, 
    chain_type='stuff'
)

def query_rag(query: str):
    """Return the RAG answer for a plaintext query."""
    print(f"Querying RAG with: {query}")
    res = rag_chain.invoke(query)
    return res.get('result') # Use .invoke() and .get('result') for new LangChain

if __name__ == '__main__':
    q = "What techniques does APT41 typically use and what mitigations are recommended?"
    print(query_rag(q))