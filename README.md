# AI-First CRM – HCP Interaction Module

## 📌 Project Overview
This project implements an AI-first CRM system focusing on Healthcare Professionals (HCPs).
It allows field representatives to log interactions using:

• Structured form  
• Conversational AI chat interface  

The system uses LangGraph and Groq LLM to process interactions intelligently.

---

## 🛠 Tech Stack

### Frontend
• React  
• Redux  
• Google Inter Font  

### Backend
• Python  
• FastAPI  

### AI Layer
• LangGraph  
• Groq LLM (gemma2-9b-it)  

### Database
• PostgreSQL / MySQL  

---

## ✨ Features

• Log interactions using form  
• Chat-based logging using AI  
• Automatic summarization  
• Sentiment analysis  
• Follow-up suggestions  
• Edit interaction records  

---

## 🤖 LangGraph Tools

1️⃣ Log Interaction Tool  
• Extracts entities  
• Saves data  
• Calls LLM  

2️⃣ Edit Interaction Tool  
• Updates records  

3️⃣ Sentiment Tool  
• Identifies user tone  

4️⃣ Summary Tool  
• Generates short summary  

5️⃣ Follow-up Tool  
• Suggests next actions  

---

## 🏗 Project Structure
ai-crm-hcp/
│
├── backend/
│ ├── main.py
│ ├── db.py
│ ├── models.py
│ ├── langgraph_agent.py
│
├── frontend/
│ ├── src/
│ ├── App.js
│ ├── store.js
│ ├── InteractionForm.js
│ ├── ChatUI.js
│
└── README.md
