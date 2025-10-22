from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# --- Import the Ollama embeddings class ---
from langchain_community.embeddings import OllamaEmbeddings
from langchain_chroma import Chroma
import os

# No longer need to load .env for the build script, as Ollama needs no key
# load_dotenv(dotenv_path=Path(__file__).parent.parent / 'mcp_server' / '.env')

DATA_DIR = Path(__file__).parent / 'data'
PERSIST_DIR = Path(__file__).parent / 'vector_db'

def build_vectorstore():
    print('Loading documents...')
    loader = DirectoryLoader(DATA_DIR, glob='**/*.txt', show_progress=True)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    split_docs = splitter.split_documents(docs)
    print(f"Total documents loaded: {len(docs)}")
    print(f"Total documents after splitting: {len(split_docs)}")

    print('Initializing local embeddings (Ollama / nomic-embed-text)...')
    
    # --- Use the local Ollama embedding model ---
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    # -------------------------------------------

    print('Storing in Chroma (this may take a moment)...')
    
    db = Chroma.from_documents(
        split_docs, 
        embedding=embeddings, 
        persist_directory=str(PERSIST_DIR)
    )

    print(f"✅ Vectorstore persisted with {len(db.get()['ids'])} entries.")
    print(f"Vectorstore is located at: {PERSIST_DIR}")

if __name__ == '__main__':
    # Make sure you have installed the new package
    try:
        from langchain_chroma import Chroma
    except ImportError:
        print("\n--- ERROR ---")
        print("Package 'langchain-chroma' not found.")
        print("Please run: pip install -U langchain-chroma")
        print("---------------\n")
        exit(1)
        
    print("Attempting to connect to Ollama...")
    print("If this hangs, make sure Ollama is running.")
    build_vectorstore()