# 🚀 Debales AI Agent (LangGraph + RAG + Gemini)

An AI-powered assistant built using LangGraph, Retrieval-Augmented Generation (RAG), HuggingFace embeddings, and Google Gemini API. It scrapes website data, stores it in a vector database, and answers user queries using AI + context retrieval.

---

## 📌 Features

- Website scraping and content extraction  
- Vector database using embeddings (HuggingFace)  
- RAG (Retrieval Augmented Generation) pipeline  
- Google Gemini integration for AI responses  
- LangGraph-based agent workflow  
- CLI-based chatbot interface  
- Smart routing between search and knowledge base  

---

## 🏗️ Tech Stack

- Python 3.10+
- LangGraph
- LangChain
- Google GenAI (Gemini API)
- HuggingFace Transformers
- FAISS / Vector DB
- BeautifulSoup / Requests

---

## 📁 Project Structure

debales_ai_agent/
│
├── main.py          # Entry point (chatbot CLI)
├── graph.py         # LangGraph workflow
├── llm.py           # Gemini LLM integration
├── scraper.py       # Website scraping logic
├── vectorstore.py   # Embeddings + vector DB
├── utils.py         # Helper functions
└── .env             # API keys (not pushed)

---

## ⚙️ Setup Instructions

### 1. Clone Project
git clone https://github.com/kishan-1029/debales_ai_agent  
cd debales_ai_agent  

---

### 2. Create Virtual Environment (optional)
python -m venv venv  
venv\Scripts\activate  

---

### 3. Install Dependencies
pip install -r requirements.txt  

---

### 4. Add API Keys (.env file)
GOOGLE_API_KEY=your_google_api_key  
SERP_API_KEY=your_serp_api_key  

OR (Windows PowerShell):
setx GOOGLE_API_KEY "your_google_api_key"  
setx SERP_API_KEY "your_serp_api_key"  

👉 Restart terminal after setting keys

---

## ▶️ Run Project

python main.py  

---

## 💬 Example Usage

You: latest AI news  
Bot: AI-generated response using web + context  

You: what is machine learning?  
Bot: RAG-based explanation from vector database  

---

## 🧠 How It Works

User Query → LangGraph Router →  
(News → SERP API | General → Vector DB) →  
Context sent to Gemini → Final Answer

---

## ⚠️ Important Notes

- Use valid Gemini API key  
- Recommended model: gemini-2.5-flash  
- Avoid image/video models (not supported for text)  
- HF warning is normal if no token is set  

---

## 🚀 Future Improvements

- Web UI (Streamlit / React)  
- Memory system  
- Multi-tool agent support  
- Streaming responses  
- FastAPI backend  

---

## 👨‍💻 Author

Kishan Vasita  
AI & Android Developer Intern