# 💬 OpenAI Enhanced Q&A ChatBot

![GitHub repo size](https://img.shields.io/github/repo-size/sg2499/OpenAI-Enhanced-QA-ChatBot)
![GitHub stars](https://img.shields.io/github/stars/sg2499/OpenAI-Enhanced-QA-ChatBot?style=social)
![Last Commit](https://img.shields.io/github/last-commit/sg2499/OpenAI-Enhanced-QA-ChatBot)
![Streamlit](https://img.shields.io/badge/Built%20With-Streamlit-orange)

This repository provides a complete **Q&A ChatBot** powered by **OpenAI’s models** and integrated with **LangChain** for prompt handling.

The project includes:
- 🧠 Interactive chatbot with **chat history**
- ⚡ Real-time **streaming responses**
- 🎛️ Sidebar controls for model, temperature, max tokens, and system prompts
- 🔐 Safe API key management via `.env`, `st.secrets`, or sidebar input
- 🌐 Deployed with a clean **Streamlit UI**

---

## 📁 Project Folder Structure

```
📦openai-enhanced-qa-chatbot/
├── new_app.py              # Main Streamlit chatbot app
├── requirements.txt        # Python dependencies
├── .env (local only)       # Environment variables (Not Included in the Repository due to Confidential Reasons)
├── README.md               # Project documentation
```

---

## 🤖 ChatBot Overview

- **Frameworks:** Streamlit + LangChain  
- **LLM Provider:** OpenAI GPT models (`gpt-4o`, `gpt-4o-mini`, `gpt-4.1`, etc.)  
- **Features:**
  - Persistent conversation history in-session
  - Streaming token-by-token responses
  - Configurable system prompts (concise/detailed)
  - Easy API key management (sidebar, `.env`, or `secrets.toml`)

---

## 🌐 Web App – Q&A Assistant

The Streamlit app allows users to:
- Type any query and get an instant response
- Stream answers live, token by token
- Adjust model settings and style of responses
- Clear history and restart conversations easily

---

## 💾 Setup Instructions

### 🔧 Clone the Repository

```bash
git clone https://github.com/sg2499/OpenAI-Enhanced-QA-Chatbot.git
cd OpenAI-Enhanced-QA-Chatbot
```

### 🐍 Create a Virtual Environment (Recommended)

```bash
conda create -n chatbot_env python=3.10
conda activate chatbot_env
```

### 📦 Install All Dependencies

```bash
pip install -r requirements.txt
```

### 🔑 Set Your OpenAI API Key

You **must** provide your own OpenAI API key. There are 3 options:

1. **.env file (recommended for local use)**  
   Create a `.env` file in the project root with:
   ```env
   OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
   ```

2. **Streamlit secrets (recommended for deployment)**  
   Create a `.streamlit/secrets.toml` file:
   ```toml
   OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxx"
   ```

3. **Sidebar input (manual each run)**  
   Paste your key into the sidebar field in the app.

> 👉 Get your OpenAI API key at: [https://platform.openai.com/account/api-keys](https://platform.openai.com/account/api-keys)

### 🚀 Run the Streamlit App

```bash
streamlit run new_app.py
```

---

## ✅ Requirements

Refer to `requirements.txt`. Key dependencies:

- `streamlit`
- `langchain`
- `langchain-openai`
- `python-dotenv`

---

## ✨ Key Features

- Modern chat interface with history
- Live streaming responses
- Customizable system prompts
- Secure key handling (no hardcoding)
- Clean, professional UI

---

## 📬 Contact

For any queries or collaboration requests, feel free to connect:

- 📧 [shaileshgupta841@gmail.com]
- 🧑‍💻 [GitHub Profile](https://github.com/sg2499)

---

> Built with ❤️ using OpenAI, LangChain, and Streamlit.
