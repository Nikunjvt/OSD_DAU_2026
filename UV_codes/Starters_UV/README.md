# 🚀 Starters UV — LangGraph & LangChain with UV Package Manager

Same as the **Starters** project but built using **UV** instead of pip — a super fast Python package manager that replaces both `pip` and `venv` together.

---

## 📁 Project Structure

```
Starters_UV/
├── .venv/                          ← virtual environment (auto created by UV)
├── .env                            ← API keys (not committed to git)
├── .python-version                 ← Python version file (auto created by UV)
├── pyproject.toml                  ← replaces requirements.txt (auto created by UV)
├── uv.lock                         ← lock file for exact versions (auto created by UV)
├── requirements.txt                ← original requirements
├── main.py                         ← default entry point
├── messages.py                     ← LangChain message types demo
├── 3_prompt_chaining.ipynb         ← Prompt chaining workflow
├── 4_batsman_workflow.ipynb        ← Parallel workflow: Cricket stats
└── coomands.txt                    ← Quick reference commands
```

---

## ⚡ UV vs Pip — Why UV?

| Task | Old way (pip) | UV way |
|---|---|---|
| Create virtual env | `python -m venv myenv` | ❌ Not needed — auto created |
| Activate venv | `myenv\Scripts\activate` | ❌ Not needed |
| Install package | `pip install langchain` | `uv add langchain` |
| Install from file | `pip install -r requirements.txt` | `uv add -r requirements.txt` |
| Run file | `python file.py` | `uv run file.py` |
| Speed | Slow | ⚡ 10-100x faster |

---

## 🛠️ UV Installation (Windows)

### Step 1: Open PowerShell as Administrator
1. Press **Windows key**
2. Type **PowerShell**
3. Right click → **"Run as Administrator"**

### Step 2: Run Official Installer
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Step 3: Close PowerShell and verify
```powershell
uv --version
```

---

## 🚀 Getting Started

### Step 1: Create UV Project
```powershell
uv init Starters_UV
cd Starters_UV
```

### Step 2: Create Virtual Environment
```powershell
uv venv
```

### Step 3: Install Dependencies

From `requirements.txt`:
```powershell
uv add -r requirements.txt
```

Or manually:
```powershell
uv add langchain langchain-groq python-dotenv langgraph
```

### Step 4: Set Up Environment Variables

Create `.env` file in the project folder:
```env
GROQ_API_KEY=your_groq_api_key_here
```

> 🆓 Get a free Groq API key at [console.groq.com](https://console.groq.com) — no credit card needed.

---

## ▶️ Running Files

### Run `.py` files
```powershell
uv run messages.py
uv run main.py
```

### Run `.ipynb` Jupyter Notebooks

**Step 1:** Add Jupyter:
```powershell
uv add jupyter ipykernel
```

**Step 2:** Launch Jupyter:
```powershell
uv run jupyter notebook
```
This opens Jupyter in browser at `http://localhost:8888` — open any `.ipynb` file and run. ✅

**Or run directly in VS Code:**
- Open `.ipynb` file in VS Code
- Click **Select Kernel** at top right
- Choose `.venv` environment ✅

---

## 📚 Files Overview

| File | Description |
|---|---|
| `messages.py` | Demonstrates `SystemMessage`, `HumanMessage`, `AIMessage` with Groq LLM |
| `main.py` | Default UV entry point |
| `3_prompt_chaining.ipynb` | Chains two LLM calls — generate blog outline then write full blog |
| `4_batsman_workflow.ipynb` | Parallel LangGraph workflow — calculates cricket batting stats |

---

## 📦 Dependencies (`pyproject.toml`)

```toml
dependencies = [
    "dotenv>=0.9.9",
    "ipykernel>=7.2.0",
    "jupyter>=1.1.1",
    "langchain>=1.2.14",
    "langchain-core>=1.2.25",
    "langchain-groq>=1.1.2",
    "langgraph>=1.1.4",
]
```

---

## 🛠️ Tech Stack

- **[UV](https://docs.astral.sh/uv/)** — Fast Python package manager
- **[LangGraph](https://langchain-ai.github.io/langgraph/)** — Stateful AI workflow graphs
- **[LangChain](https://python.langchain.com/)** — LLM abstraction and message types
- **[Groq](https://console.groq.com)** — Fast LLM inference (Llama 3.3 70B)
- **Python 3.13+**

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
