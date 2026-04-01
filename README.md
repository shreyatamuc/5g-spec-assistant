# 5G Spec Assistant

A full-stack Retrieval-Augmented Generation (RAG) application for querying 3GPP 5G specifications with citation-backed answers.

## Overview

This project lets a user ask technical questions about 5G specifications, such as:

- "Explain RRC Reconfiguration"
- "Where does 38.331 define X?"

The system retrieves relevant chunks from a 3GPP specification, sends the retrieved context to a local LLM, and returns an answer along with supporting citations.

## Tech Stack

- **Frontend:** React + Vite
- **Backend:** FastAPI
- **Vector Database:** Qdrant
- **Embeddings:** sentence-transformers (`all-MiniLM-L6-v2`)
- **LLM Runtime:** Ollama
- **Document Source:** 3GPP TS 38.331

## Features

- Semantic search over 5G spec content
- Local vector storage with Qdrant
- Local LLM answer generation with Ollama
- Citation-backed responses
- Simple web UI for querying the spec

## Project Structure

```text
5g-spec-assistant/
  backend/
    app.py
    ingest.py
    retrieve.py
    rag.py
    llm.py
  frontend/
    src/
      App.jsx
  data/
  README.md