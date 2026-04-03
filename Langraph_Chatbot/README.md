# 🤖 LangGraph Chatbot with Streamlit UI

A fully functional **AI chatbot** built with LangGraph and Streamlit — featuring persistent memory within a session using `InMemorySaver` checkpointing. Chat with Llama 3.3 70B (via Groq) through a clean web interface.

---

## 📁 Project Structure

```
├── langgraph_backend.py     # LangGraph chatbot logic with memory checkpointing
├── streamlit_frontend.py    # Streamlit web UI for the chatbot
├── requirements.txt         # Python dependencies
├── .env                     # API keys (not committed to git)
└── commands.txt             # Quick reference commands
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create and Activate Virtual Environment

```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# Linux / Mac
python -m venv myenv
source myenv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> 🆓 Get a **free Groq API key** at [console.groq.com](https://console.groq.com) — no credit card needed.

### 5. Run the Chatbot

```bash
streamlit run streamlit_frontend.py
```

Then open your browser at `http://localhost:8501`

---

## 🧠 How It Works

### Backend — `langgraph_backend.py`

- Uses **LangGraph** `StateGraph` to define a simple chat workflow
- State holds the full **message history** using `add_messages` (appends instead of overwriting)
- `InMemorySaver` checkpointer stores conversation state in RAM — chatbot remembers the full conversation within the session
- LLM: **Llama 3.3 70B** via Groq API

```
START → chat_node → END
```

### Frontend — `streamlit_frontend.py`

- Built with **Streamlit** for a clean chat UI
- Uses `st.session_state` to persist message history across reruns
- Each conversation is tied to a `thread_id` via LangGraph config — enabling memory per session
- Displays full conversation history with proper user/assistant roles

---

## 💬 Features

- ✅ Conversational memory — remembers what was said earlier in the chat
- ✅ Clean chat UI with user and assistant bubbles
- ✅ Powered by Llama 3.3 70B (fast & free via Groq)
- ✅ Session-based persistence using `InMemorySaver`

---

## 📦 Requirements

```
langgraph
langchain
langchain-groq
streamlit
python-dotenv
```

---

## 🛠️ Tech Stack

- **[LangGraph](https://langchain-ai.github.io/langgraph/)** — Stateful AI workflow graph
- **[LangChain](https://python.langchain.com/)** — LLM abstraction and message types
- **[Groq](https://console.groq.com)** — Fast LLM inference (Llama 3.3 70B)
- **[Streamlit](https://streamlit.io)** — Web UI framework
- **Python 3.10+**

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
