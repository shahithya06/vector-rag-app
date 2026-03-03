# 📑 Contract Risk Navigator

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![Vector DB](https://img.shields.io/badge/Vector%20DB-ChromaDB-green)

Enterprise-grade Vector RAG system for semantic contract clause retrieval, risk detection, and corrective analysis using ChromaDB and Streamlit.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Motivation](#motivation)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Roadmap](#roadmap)

---

## 📖 Overview

**Contract Risk Navigator** is an AI-powered legal intelligence system that enables organizations to:

- Detect risky clauses
- Compare contracts against standard templates
- Retrieve clauses using semantic search
- Generate structured risk reports

Built using **Vector RAG (ChromaDB)** with a **Corrective Retrieval layer** and a professional **Streamlit UI**.

---

## 🎯 Motivation

Large enterprises manage thousands of vendor contracts across jurisdictions and versions.

Legal teams struggle to:

- Detect unlimited liability clauses
- Track deviations from standard templates
- Compare contract versions
- Answer questions like:

> “Show all contracts with unlimited liability clauses.”

This project solves that problem using semantic retrieval and automated risk scoring.

---

## 🚀 Key Features

- 🔎 **Semantic Clause Retrieval** using Vector Embeddings
- 🛠️ **Corrective RAG Layer** with confidence-based re-query
- ⚖️ **Automated Risk Classification Engine**
- 📊 **Executive Dashboard UI (Streamlit)**
- 📁 Clause-level chunking with metadata filtering
- 📑 Structured risk reporting (Vendor, Clause, Severity, Action)

---

## 🏗 Architecture

Contracts → Clause Chunking → Embeddings → ChromaDB
↓
User Query → Vector Retrieval → Corrective RAG
↓
Risk Engine → Structured Report → Streamlit UI


---

## ⚙️ Prerequisites

- Python 3.9+
- pip
- virtualenv (recommended)

Python libraries:

- streamlit
- chromadb
- sentence-transformers
- pandas
- numpy

---
## 🛠 Installation

# Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# ▶️ Usage

1️⃣ Ingest Contracts into Vector DB

python ingestion.py

2️⃣ Run Streamlit Dashboard

streamlit run app.py

3️⃣ Example Queries

Show all contracts with unlimited liability clause
Find indemnity clauses that deviate from standard template

# 🔧 Configuration
Environment Variables (Optional)
Create a .env file if integrating LLM APIs:

OPENAI_API_KEY=your_key_here

# Vector DB Storage

ChromaDB persists locally in:
/vectordb

# 📂 Project Structure

contract-risk-navigator/
│
├── data/
│   ├── vendor_contracts.json
│   └── standard_template.json
│
├── vectordb/
│
├── embeddings.py
├── ingestion.py
├── retrieval.py
├── corrective_rag.py
├── risk_engine.py
├── app.py
├── requirements.txt
└── README.md

# 🛣 Roadmap

- PDF contract ingestion
- Multi-version contract comparison
- LLM-powered executive summary
- Role-based access control
- Deployment with FastAPI backend
- Cloud deployment (AWS/GCP)