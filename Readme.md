Threat Hunter — Agentic RAG System

This project implements an autonomous agent designed to assist Security Operations Center (SOC) analysts in the initial investigation of Indicators of Compromise (IOCs), such as IP addresses and domain names. It automates the process of gathering data from external tools and enriching it with contextual information from a local knowledge base using Retrieval-Augmented Generation (RAG) powered by local LLMs via Ollama.

Features

Automated IOC Triage: Takes an IP or domain as input and orchestrates an investigation workflow.

External Tool Integration: Queries external services like ipinfo.io and VirusTotal via a dedicated FastAPI microservice (mcp_server). (WHOIS via hackertarget is currently unreliable).

Local RAG Enrichment: Uses Ollama to run embedding (nomic-embed-text) and LLM (llama3:8b) models locally. Queries a Chroma vector database built from your custom data (e.g., MITRE ATT&CK, threat reports) for relevant context.

Local & Private: Core AI processing (embedding generation, LLM querying) happens on your machine, ensuring data privacy and avoiding API costs/rate limits for AI models.

Consolidated Reporting: Generates a structured report summarizing findings from tools and the RAG analysis.

Simple Interfaces: Can be run via command-line or a basic Streamlit web UI.

Architecture

The system is composed of four main components:

MCP Server (mcp_server/): A FastAPI application providing API endpoints for external cybersecurity tools (IP lookup, VirusTotal, WHOIS).

RAG System (rag_system/): Manages the knowledge base. Includes scripts to build a Chroma vector store from text files in the data/ directory using Ollama embeddings and query it.

Agent (agent/): The core orchestrator. It calls the MCP server, queries the RAG system using Ollama's LLM, makes simple decisions, and generates the final report.

UI (ui/): A Streamlit application providing a simple web interface to interact with the agent.

Tech Stack

Backend: Python 3.x, FastAPI, Uvicorn

AI/LLM: LangChain (Orchestration, RAG), Ollama (Local LLM/Embedding Server), ChromaDB (Vector Store)

Frontend: Streamlit

Core Libraries: requests, python-dotenv, langchain-community, langchain-chroma

Setup Instructions

Prerequisites:

Python 3.9+

Git

Ollama installed and running.

Steps:

Clone the Repository:

git clone https://github.com/Killfrenzy-ai/threat-hunter-agentic-rag.git
cd threat-hunter-agentic-rag


Run Setup Script:
This script creates a Python virtual environment (venv) and installs core dependencies.

chmod +x setup.sh # Ensure the script is executable
./setup.sh


Note: The original setup.sh might install Google GenAI libs; they are not strictly needed for the Ollama setup but won't hurt.

Activate Virtual Environment:

# Linux/macOS
source venv/bin/activate
# Windows (Git Bash/WSL)
source venv/Scripts/activate
# Windows (Command Prompt/PowerShell)
.\venv\Scripts\activate


Install Additional Ollama/Chroma Dependencies:
(If not already included or if you encounter import errors later)

pip install ollama langchain-community langchain-chroma


Download Ollama Models:
Pull the required LLM and embedding models.

ollama pull llama3:8b
ollama pull nomic-embed-text


Verify Ollama is running (usually in the background or via ollama serve if needed).

Configure API Keys for External Tools:

Copy the example environment file:

cp .env

Edit .env and add your API key for VirusTotal. 

Populate RAG Data:

Add relevant .txt files (threat reports, MITRE ATT&CK data, security policies, etc.) into the rag_system/data/ directory and its subfolders (like threat_reports/). See rag_system/data/mitre_attack.txt and rag_system/data/threat_reports/apt41_report.txt for examples.

Build the Vector Store:
This script will load data from rag_system/data/, create embeddings using Ollama, and save them to rag_system/vector_db/.

python rag_system/build_vectorstore.py


(Ensure Ollama is running before executing this).

Running the Application

Make sure your virtual environment is activated (source venv/bin/activate or .\venv\Scripts\activate).

Start the MCP Server:
Open a terminal in the project root directory.

uvicorn mcp_server.main:app --reload --port 8000


Keep this terminal running.

Run an Investigation (CLI):
Open a new terminal in the project root directory (and activate the venv).

python agent/main.py <IP_OR_DOMAIN>
# Example:
python agent/main.py 45.9.148.117


Run the Web UI (Optional):
Open a new terminal in the project root directory (and activate the venv).

streamlit run ui/app.py


This will open the interface in your web browser.

Adding Knowledge

To improve the agent's contextual understanding:

Place additional plain text (.txt) files containing cybersecurity intelligence (threat reports, technique details, tool manuals, incident response plans) into the rag_system/data/ directory or subdirectories.

Re-run the build script to update the vector store:

python rag_system/build_vectorstore.py


TODO / Future Enhancements

Implement Full LangGraph: Convert agent/graph.py to use LangGraph's state machine for more robust and complex workflows (e.g., conditional tool use, retries).

Add More Tools: Integrate tools like Shodan, AbuseIPDB, Passive DNS lookups into the mcp_server.

Improve WHOIS: Replace the current unreliable WHOIS endpoint with a more robust library (python-whois) or a reliable API.

MCP Server Authentication: Add an API key or other mechanism to secure the mcp_server.

Error Handling: Enhance error handling in the agent and MCP server.

Streaming Output: Implement streaming in the UI for a more interactive feel during LLM generation.

Configuration: Make model names (Ollama) and other settings configurable.

License

This project is licensed under the MIT License - see the LICENSE file for details.