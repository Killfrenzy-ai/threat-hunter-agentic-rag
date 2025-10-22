#!/usr/bin/env bash
set -e


printf "\n=== Threat Hunter Agentic RAG Setup ===\n"


# Create venv
python3 -m venv venv
source venv/bin/activate


pip install --upgrade pip


# Core dependencies
pip install fastapi uvicorn requests python-dotenv langchain chromadb streamlit


# Google GenAI (Gemini) and LangChain integration
pip install google-generativeai langchain-google-genai


# Optional useful libraries
pip install shodan


printf "\n✅ Install complete. Activate venv with: source venv/bin/activate\n"


printf "\nTo start MCP server:\n cd mcp_server && uvicorn main:app --reload\n"
printf "\nTo build RAG vectorstore:\n python rag_system/build_vectorstore.py\n"