# 🛠️ LangGraph Tool-Calling Chatbot with Streamlit UI

A powerful **AI chatbot** with tool-calling capabilities built using LangGraph and Streamlit. The chatbot can search the web, perform calculations, and fetch stock prices — all while maintaining **persistent conversation history** across sessions using SQLite.

---

## 📁 Project Structure

```
├── langgraph_tool_backend.py       # LangGraph backend with tools and SQLite persistence
├── streamlit_frontend_tool.py      # Streamlit UI with multi-chat sidebar
├── chatbot.db                      # SQLite database (auto-created, stores all chats)
├── requirements.txt                # Python dependencies
└── .env                            # API keys (not committed to git)
```

---

## 🧠 How It Works

### Graph Flow

```
User Message
      ↓
  chat_node (Gemini decides: answer or use a tool?)
      ↓ (tool needed)          ↓ (no tool needed)
  tool_node                   END
  (runs the tool)
      ↓
  chat_node (reads result, responds)
      ↓
     END
```

The graph loops between `chat_node` and `tool_node` until Gemini gives a final plain text answer.

---

## 🔧 Tools Available

| Tool | Description |
|---|---|
| 🔍 **DuckDuckGo Search** | Searches the web for real-time information |
| 🧮 **Calculator** | Performs add, subtract, multiply, divide on two numbers |
| 📈 **Stock Price** | Fetches latest stock price data via Alpha Vantage API |

---

## 💾 Persistence

- Uses **SQLite** (`chatbot.db`) via `SqliteSaver` checkpointer
- Every conversation is stored with a unique `thread_id`
- Conversations **persist across app restarts** — all chat history is saved to disk
- Previous chats can be reloaded from the sidebar

---

## 🖥️ Streamlit UI Features

- ✅ **Multi-chat support** — start new chats, switch between past conversations from the sidebar
- ✅ **Tool status indicator** — shows `🔧 Using tool...` while a tool is running, `✅ Tool finished` when done
- ✅ **Streaming responses** — AI response streams token by token in real time
- ✅ **Conversation history** — all past chats loaded from SQLite on startup
- ✅ **UUID-based thread IDs** — each chat session gets a unique ID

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
GOOGLE_API_KEY=your_google_api_key_here
```

> Get a **Google API key** at [aistudio.google.com](https://aistudio.google.com)

### 5. Run the Chatbot

```bash
streamlit run streamlit_frontend_tool.py
```

Then open your browser at `http://localhost:8501`

---

## 💬 Example Queries

| Query | Tool Used |
|---|---|
| `"What is the latest news on AI?"` | 🔍 DuckDuckGo Search |
| `"What is 1250 multiplied by 3.5?"` | 🧮 Calculator |
| `"What is the current stock price of AAPL?"` | 📈 Stock Price |
| `"What is the capital of France?"` | 🤖 Direct LLM (no tool needed) |

---

## 📦 Requirements

```
langchain-community
langchain-google-genai
langchain
langchain-core
langgraph
langgraph-checkpoint-sqlite
duckduckgo-search
streamlit
python-dotenv
```

---

## 🛠️ Tech Stack

- **[LangGraph](https://langchain-ai.github.io/langgraph/)** — Stateful graph with tool-calling loop
- **[LangChain](https://python.langchain.com/)** — Tools, messages, and LLM abstraction
- **[Google Gemini](https://aistudio.google.com)** — LLM for reasoning and tool decisions (`gemini-2.5-flash`)
- **[DuckDuckGo](https://pypi.org/project/duckduckgo-search/)** — Web search tool
- **[Alpha Vantage](https://www.alphavantage.co/)** — Stock price API
- **[SQLite](https://www.sqlite.org/)** — Persistent conversation storage
- **[Streamlit](https://streamlit.io)** — Web UI framework
- **Python 3.10+**

---

## ⚠️ Known Limitation

In `get_stock_price`, the `symbol` parameter is currently hardcoded to `IBM` in the API URL. To fix this, update the URL in `langgraph_tool_backend.py`:

```python
# Change this:
url = f"...&symbol=IBM&..."

# To this:
url = f"...&symbol={symbol}&..."
```

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
