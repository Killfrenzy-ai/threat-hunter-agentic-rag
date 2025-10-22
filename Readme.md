# 🕵️‍♂️ Threat Hunter — Agentic RAG System

An **autonomous agent** designed to assist Security Operations Center (SOC) analysts in the **initial investigation of Indicators of Compromise (IOCs)** such as IP addresses and domain names.
It automates data gathering from external tools and enriches context using **Retrieval-Augmented Generation (RAG)** powered by **local LLMs via Ollama**.

---

## 🚀 Features

* **Automated IOC Triage:** Takes an IP or domain as input and orchestrates a complete investigation workflow.
* **External Tool Integration:** Queries external services like **ipinfo.io**, **VirusTotal**, and (optionally) **WHOIS** via a dedicated FastAPI microservice (`mcp_server`).
* **Local RAG Enrichment:** Uses **Ollama** to run embedding (`nomic-embed-text`) and LLM (`llama3:8b`) models locally. Queries a **Chroma vector database** built from your custom data (e.g., MITRE ATT&CK, threat reports).
* **Local & Private:** All core AI processing happens locally—no API costs or cloud exposure.
* **Consolidated Reporting:** Generates a structured summary of findings combining tool data and RAG analysis.
* **Simple Interfaces:** Operate via **command line** or **Streamlit web UI**.

---

## 🏗️ Architecture Overview

| Component                      | Description                                                                                              |
| ------------------------------ | -------------------------------------------------------------------------------------------------------- |
| **MCP Server** (`mcp_server/`) | FastAPI service providing API endpoints for external cybersecurity tools (IP lookup, VirusTotal, WHOIS). |
| **RAG System** (`rag_system/`) | Manages the local knowledge base. Builds and queries a Chroma vector store using Ollama embeddings.      |
| **Agent** (`agent/`)           | Core orchestrator that calls the MCP server, queries the RAG system, and generates reports.              |
| **UI** (`ui/`)                 | Streamlit-based web interface for interactive investigations.                                            |

---

## ⚙️ Tech Stack

* **Backend:** Python 3.x, FastAPI, Uvicorn
* **AI / LLM:** LangChain (Orchestration & RAG), Ollama (Local Models), ChromaDB (Vector Store)
* **Frontend:** Streamlit
* **Core Libraries:** `requests`, `python-dotenv`, `langchain-community`, `langchain-chroma`

---

## 🧩 Setup Instructions

### Prerequisites

* Python **3.9+**
* **Git**
* **Ollama** installed and running

---

### 1. Clone the Repository

```bash
git clone https://github.com/Killfrenzy-ai/threat-hunter-agentic-rag.git
cd threat-hunter-agentic-rag
```

---

### 2. Run the Setup Script

This creates a virtual environment and installs dependencies.

```bash
chmod +x setup.sh
./setup.sh
```

> Note: The setup script may install Google GenAI libraries; these are optional for Ollama-based setups.

---

### 3. Activate the Virtual Environment

```bash
# Linux / macOS
source venv/bin/activate

# Windows (Git Bash / WSL)
source venv/Scripts/activate

# Windows (Command Prompt / PowerShell)
.\venv\Scripts\activate
```

---

### 4. Install Additional Dependencies

```bash
pip install ollama langchain-community langchain-chroma
```

---

### 5. Download Ollama Models

```bash
ollama pull llama3:8b
ollama pull nomic-embed-text
```

Ensure Ollama is running (background service or `ollama serve`).

---

### 6. Configure API Keys

Copy and edit the environment file:

```bash
cp .env.example .env
```

Add your **VirusTotal API key** and any other required keys.

---

### 7. Populate RAG Data

Add relevant `.txt` files (e.g., threat reports, MITRE ATT&CK data, policies) to:

```
rag_system/data/
```

Example structure:

```
rag_system/data/
 ├── mitre_attack.txt
 └── threat_reports/
     └── apt41_report.txt
```

---

### 8. Build the Vector Store

```bash
python rag_system/build_vectorstore.py
```

> Ensure **Ollama** is running before executing this command.

---

## 🧠 Running the Application

### Start the MCP Server

```bash
uvicorn mcp_server.main:app --reload --port 8000
```

Keep this terminal running.

---

### Run an Investigation (CLI)

```bash
python agent/main.py <IP_OR_DOMAIN>

# Example:
python agent/main.py 45.9.148.117
```

---

### Run the Web UI (Optional)

```bash
streamlit run ui/app.py
```

Your default browser will open the Threat Hunter interface.

---

## 🧾 Adding Knowledge

To improve contextual reasoning:

1. Add new `.txt` intelligence files to `rag_system/data/`.
2. Rebuild the vector store:

   ```bash
   python rag_system/build_vectorstore.py
   ```

---

## 🔮 TODO / Future Enhancements

* [ ] Implement **LangGraph** workflows for better agent orchestration.
* [ ] Integrate more tools (Shodan, AbuseIPDB, Passive DNS).
* [ ] Replace WHOIS with a robust API or library (`python-whois`).
* [ ] Add authentication to `mcp_server`.
* [ ] Enhance error handling and retry logic.
* [ ] Enable streaming output in the Streamlit UI.
* [ ] Make model names and paths configurable.

---

## 📜 License

This project is licensed under the **MIT License** — see the `LICENSE` file for details.
