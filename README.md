# 🩺 AI-Powered Medical Chatbot

An **AI-powered medical chatbot** built with **Streamlit**, **LangChain**, and **HuggingFace**.  
It supports **conversational Q&A** and **PDF uploads** for context-aware answers, allowing users to ask medical queries **with or without document references**.

---

## ✨ Features

- 💬 **Conversational AI** – Chat with the bot like a medical assistant  
- 📄 **PDF Upload** – Upload medical documents, research papers, or guides for enhanced context  
- 🧠 **Context-Aware Answers** – Uses **FAISS** vector search for precise responses  
- 🎨 **User-Friendly UI** – Streamlit-based interface, simple and intuitive  

---

## 🛠️ Tech Stack

- **Frontend & UI**: Streamlit  
- **Embeddings & NLP**: HuggingFace (sentence-transformers)  
- **Vector Store**: FAISS (CPU)  
- **Conversational Model**: Mistral LLM  

---

## 🚀 Installation

1. Clone the repository:  
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   cd MedChatbot
2. Create and activate a virtual environment:
   ```bash
   pip install -r requirements.txt
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
4.Add your GROQ and HuggingFace API token in an .env file:
   ```bash
  GROQ_API_KEY=
   HF_TOKEN=
```
🎯 Usage

Run the chatbot locally:
```bash
streamlit run chatbot.py
```

5 Upload PDFs (optional) for context-aware responses

Type medical questions directly to chat

Clear chat anytime to start fresh
