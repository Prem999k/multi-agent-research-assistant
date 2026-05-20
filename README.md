# Multi-Agent AI Research Assistant

An AI-powered Multi-Agent Research System built using LangChain, Mistral AI, Tavily Search, and Streamlit.

https://multi-agent-research-assistant-premkumark.streamlit.app/

This project demonstrates how multiple AI agents can collaborate together to perform autonomous research workflows including:
- Web searching
- URL scraping
- Research report generation
- AI-based report reviewing

---

# Features

- Multi-Agent Architecture
- Tavily Web Search Integration
- Intelligent URL Scraping
- Automated Research Report Generation
- AI Critic & Feedback System
- Streamlit User Interface
- Mistral AI Integration
- Modular Agentic AI Workflow

---

# Tech Stack

## AI / LLM
- Mistral AI
- LangChain
- LangGraph

## Backend
- Python

## Frontend
- Streamlit

## Tools & APIs
- Tavily Search API
- BeautifulSoup
- Requests

---

# Project Architecture

```text
User Query
    ↓
Search Agent
    ↓
Reader Agent
    ↓
Writer Chain
    ↓
Critic Chain
    ↓
Final Research Report
```

---

# Agents Used

## Search Agent
Responsible for:
- Searching the web
- Finding reliable information
- Retrieving relevant URLs

## Reader Agent
Responsible for:
- Selecting best URLs
- Scraping website content
- Extracting deeper information

## Writer Chain
Responsible for:
- Writing structured reports
- Summarizing research
- Organizing findings professionally

## Critic Chain
Responsible for:
- Reviewing generated reports
- Providing feedback
- Scoring research quality

---

# Folder Structure

```text
Multi-Agent-System/
│
├── app.py
├── agents.py
├── pipeline.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/multi-agent-research-assistant.git
```

## Navigate to Project

```bash
cd multi-agent-research-assistant
```

## Create Virtual Environment

```bash
uv venv
```

## Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

# Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

# Run Streamlit App

```bash
.\.venv\Scripts\python.exe -m streamlit run app.py
```

---

# Example Workflow

1. User enters research topic
2. Search Agent searches the web
3. Reader Agent scrapes relevant URLs
4. Writer Agent generates detailed report
5. Critic Agent reviews report quality
6. Final report displayed in Streamlit UI

---

# Example Research Topics

- Future of Artificial Intelligence
- Latest Trends in Cybersecurity
- Impact of Quantum Computing
- Future of Cloud Gaming
- AI in Healthcare

---

# Requirements

- Python 3.11+
- Tavily API Key
- Mistral API Key

---

# Core Libraries

- langchain
- langchain-core
- langchain-community
- langchain-mistralai
- tavily-python
- streamlit
- beautifulsoup4
- requests
- rich

---

# Future Improvements

- RAG Integration
- Memory Systems
- Multi-Modal Support
- PDF Export
- Voice Assistant
- Autonomous Planning
- Agent Memory
- Async Workflows
- Vector Databases

---

# Learning Outcomes

This project helps understand:
- Agentic AI
- Multi-Agent Systems
- LangChain Workflows
- AI Tool Calling
- LLM Orchestration
- Streamlit Deployment
- AI Research Pipelines

---
