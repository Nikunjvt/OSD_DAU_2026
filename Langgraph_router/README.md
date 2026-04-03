# 🔀 LangGraph Router — RAG vs LLM

A **smart routing chatbot** built with LangGraph that automatically decides whether to answer a question using **RAG (Retrieval Augmented Generation)** from a local knowledge base, or a direct **LLM call** — based on the topic of the question.

---

## 📁 Project Structure

```
├── langgraph_router.ipynb     # Main notebook — full router workflow
├── simple_chain.py            # Simple LangChain chain demo (prompt | model | parser)
├── usa.txt                    # Knowledge base document (U.S. Economy)
├── requirements.txt           # Python dependencies
├── .env                       # API keys (not committed to git)
└── commands.txt               # Quick reference commands
```

---

## 🧠 How It Works

The workflow routes each user question to the right handler:

```
User Question
      ↓
  Supervisor (function_1)
  Classifies: USA topic or Not?
      ↓
   Router
  /       \
RAG        LLM
(function_2) (function_3)
  ↓           ↓
 END         END
```

### Routing Logic
- If the question is **related to USA** → routes to **RAG node** — retrieves relevant chunks from `usa.txt` using ChromaDB and answers using context
- If the question is **not related to USA** → routes to **LLM node** — answers directly using Gemini's general knowledge

---

## 🔧 Components

| Component | Description |
|---|---|
| **Supervisor node** | Classifies the user query using Gemini + Pydantic structured output |
| **Router function** | Conditional edge that checks classification and routes accordingly |
| **RAG node** | Loads `usa.txt`, splits into chunks, embeds with HuggingFace BGE, stores in ChromaDB, retrieves top 3 relevant chunks |
| **LLM node** | Sends question directly to Gemini for general knowledge answers |
| **AgentState** | Maintains message history using `operator.add` as reducer |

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
GROQ_API_KEY=your_groq_api_key_here
```

> Get a **Google API key** at [aistudio.google.com](https://aistudio.google.com)

### 5. Run the Notebook

```bash
jupyter notebook langgraph_router.ipynb
```

---

## 💬 Example Queries

| Question | Route | Reason |
|---|---|---|
| `"What is the GDP of USA?"` | ✅ RAG | Contains "usa" → retrieves from usa.txt |
| `"What is the industrial growth of USA?"` | ✅ RAG | Contains "usa" → retrieves from usa.txt |
| `"What is today's weather?"` | 🤖 LLM | Not USA related → direct LLM call |
| `"Who is Elon Musk?"` | 🤖 LLM | Not USA related → direct LLM call |

---

## 📦 Requirements

```
langchain-community
langchain-google-genai
langchain-groq
langchain-huggingface
langchain
langgraph
chromadb
faiss-cpu
pypdf
sentence-transformers
pydantic
python-dotenv
grandalf
```

---

## 🛠️ Tech Stack

- **[LangGraph](https://langchain-ai.github.io/langgraph/)** — Stateful graph with conditional routing
- **[LangChain](https://python.langchain.com/)** — Chains, prompts, retrievers, parsers
- **[Google Gemini](https://aistudio.google.com)** — LLM for classification and answering (`gemini-2.5-flash`)
- **[HuggingFace BGE](https://huggingface.co/BAAI/bge-small-en)** — Embedding model (`BAAI/bge-small-en`)
- **[ChromaDB](https://www.trychroma.com/)** — Local vector database for RAG
- **[Pydantic](https://docs.pydantic.dev/)** — Structured output parsing
- **Python 3.10+**

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
