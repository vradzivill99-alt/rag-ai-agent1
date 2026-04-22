## 🚀 Live Capabilities

- AI-powered question answering API
- Context-aware responses using RAG
- Production-style backend architecture
# RAG AI Assistant (Production-Style)

## Overview
This project is a production-style Retrieval-Augmented Generation (RAG) system built with FastAPI and LangChain.

It demonstrates how to integrate LLMs into real backend systems with retrieval, context-awareness, and API access.

## Features
- Context-aware AI responses using RAG
- Vector search with FAISS
- REST API (FastAPI)
- Scalable architecture for AI-powered applications

## Tech Stack
- Python
- FastAPI
- LangChain
- OpenAI API
- FAISS (vector database)

## Architecture
User Query → Embeddings → Vector Search → Context Injection → LLM → Response

## How to Run

```bash
pip install -r requirements.txt
uvicorn app:app --reload

## 📊 Impact

- Simulates real-world AI backend system
- Demonstrates LLM integration into production workflows
- Designed for scalability and automation use cases

## Environment Variables

Set your OpenAI API key:

## ⚙️ Use Cases

- Business automation
- AI-powered workflows
- Backend AI systems

```bash
export OPENAI_API_KEY=your_key_here
