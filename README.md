🚀 DocFy 
LLM-powered Query System

A FastAPI-based application that integrates LangChain, FAISS, and HuggingFace Transformers to provide AI-powered question answering over a custom document set.

📌 Features
Semantic Search using FAISS vector store and all-MiniLM-L6-v2 embeddings

Natural Language Answers generated via Google FLAN-T5 model

FastAPI Backend with a /hackrx/run endpoint for handling queries

JSON-based API for easy integration with frontend apps

Custom Document Retrieval using LangChain's RetrievalQA pipeline

🛠️ Tech Stack

Backend: FastAPI

Vector Store: FAISS

Embeddings: SentenceTransformer

LLM: HuggingFace FLAN-T5

Deployment-ready: Render / Railway / Any container-based platform

📂 Project Structure

	📦 hackrx-llm
	 ┣ 📜 main.py              # FastAPI backend code
	 ┣ 📜 requirements.txt     # Dependencies
	 ┣ 📜 README.md            # Project documentation
	 ┣ 📂 faiss_index          # Prebuilt FAISS vector store
	

 📡 API Usage
	Endpoint: POST /hackrx/run

Request Body:


	{
	  "documents": "Optional document string",
	  "questions": ["What is the main purpose of HackRX?"]
	}

Response:

	{
	  "answer": "HackRX is a platform..."
	}


🚀 Getting Started

1️⃣ Clone the repository

	git clone https://github.com/sharkgitz/docfy.git
	cd hackrx-llm

2️⃣ Install dependencies

	pip install -r requirements.txt

3️⃣ Run the FastAPI server

	uvicorn main:app --reload

Server runs on: http://127.0.0.1:8000

4️⃣ Test the API

	curl -X POST http://127.0.0.1:8000/hackrx/run \
	  -H "Content-Type: application/json" \
	  -d '{"documents":"", "questions":["What is HackRX?"]}'


