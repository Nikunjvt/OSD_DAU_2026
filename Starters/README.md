# 🦜🔗 LangGraph Starters

A hands-on collection of **LangGraph** and **LangChain** workflow notebooks designed to teach agentic AI concepts step by step — from simple LLM calls to stateful chatbots with memory and tool use.

---

## 📁 Project Structure

```
├── 1_bmi_workflow.ipynb                  # Sequential workflow: BMI calculator
├── 2_simple_llm_workflow.ipynb           # Basic LLM Q&A with LangGraph
├── 3_prompt_chaining.ipynb               # Prompt chaining: Blog generator
├── 4_batsman_workflow.ipynb              # Parallel workflow: Cricket stats
├── 5_UPSC_essay_workflow.ipynb           # Parallel + structured output: Essay evaluator
├── 6_quadratic_equation_workflow.ipynb   # Conditional workflow: Quadratic solver
├── 7_review_reply_workflow.ipynb         # Conditional workflow: Review sentiment & reply
├── 8_X_post_generator.ipynb             # Loop workflow: AI tweet generator with feedback
├── 9_basic_chatbot.ipynb                 # Stateful chatbot using message history
├── 10_persistence.ipynb                  # Chatbot with memory persistence (InMemorySaver)
├── messages.py                           # LangChain message types demo
├── prompt_template.py                    # LangChain PromptTemplate demo
├── with_structured_output_pydantic.py    # Structured output using Pydantic
├── with_structured_output_typeddict.py   # Structured output using TypedDict
├── requirements.txt                      # Python dependencies
└── .env                                  # API keys (not committed to git)
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/langgraph-starters.git
cd langgraph-starters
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

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> 🆓 Get a **free Groq API key** at [console.groq.com](https://console.groq.com) — no credit card needed, generous free tier.

### 5. Run the Notebooks

```bash
jupyter notebook
```

---

## 📚 Notebooks Overview

### 🔷 Sequential Workflows

| Notebook | Description |
|---|---|
| `1_bmi_workflow.ipynb` | Build a simple sequential graph that calculates BMI and categorizes the result (Underweight / Normal / Overweight / Obese) |
| `2_simple_llm_workflow.ipynb` | Wrap an LLM call inside a LangGraph state machine — covers state definition, nodes, edges, and graph compilation |
| `3_prompt_chaining.ipynb` | Chain two LLM calls: first generate a blog outline, then use that outline to write a full blog post |

### 🔷 Parallel Workflows

| Notebook | Description |
|---|---|
| `4_batsman_workflow.ipynb` | Calculate cricket batting stats (Strike Rate, Balls per Boundary, Boundary %) in parallel nodes and merge results |
| `5_UPSC_essay_workflow.ipynb` | Evaluate an essay on Language, Analysis, and Clarity in parallel using structured output (Pydantic), then compute an average score |

### 🔷 Conditional Workflows

| Notebook | Description |
|---|---|
| `6_quadratic_equation_workflow.ipynb` | Solve a quadratic equation — routes to real roots, repeated roots, or no real roots based on the discriminant |
| `7_review_reply_workflow.ipynb` | Detect sentiment of a product review and route to a positive reply or a negative diagnosis + response workflow |

### 🔷 Loop / Feedback Workflows

| Notebook | Description |
|---|---|
| `8_X_post_generator.ipynb` | Generate a tweet, evaluate it with a second LLM, and loop with feedback until approved or max iterations reached |

### 🔷 Chatbot Workflows

| Notebook | Description |
|---|---|
| `9_basic_chatbot.ipynb` | A basic conversational chatbot using `add_messages` for message history — highlights the stateless limitation |
| `10_persistence.ipynb` | Adds `InMemorySaver` checkpointing to persist state across multiple invocations using `thread_id` |

---

## 🐍 Standalone Scripts

| File | Description |
|---|---|
| `messages.py` | Demonstrates `SystemMessage`, `HumanMessage`, `AIMessage` with a multi-turn conversation |
| `prompt_template.py` | Shows how to use LangChain `PromptTemplate` with variable substitution |
| `with_structured_output_pydantic.py` | Extract structured data (sentiment, pros, cons, themes) from a product review using Pydantic schema |
| `with_structured_output_typeddict.py` | Same as above but using `TypedDict` schema instead of Pydantic |

---

## 🛠️ Tech Stack

- **[LangGraph](https://langchain-ai.github.io/langgraph/)** — Build stateful, multi-step AI workflows as graphs
- **[LangChain](https://python.langchain.com/)** — LLM abstraction, prompt templates, message types
- **[Groq](https://console.groq.com)** — Fast LLM inference API (uses Llama 3.3 70B)
- **[Pydantic](https://docs.pydantic.dev/)** — Data validation and structured output schemas
- **Python 3.13+**

---

## 🧠 Concepts Covered

- StateGraph, nodes, edges (sequential, parallel, conditional)
- TypedDict state management
- Prompt chaining and prompt templates
- Structured output (Pydantic & TypedDict)
- LangChain message types (System, Human, AI)
- Conditional routing with `Literal` types
- Loop/feedback patterns with iteration control
- Chatbot memory using `add_messages`
- State persistence with `InMemorySaver` and `thread_id`

---

## 📦 Requirements

```
langgraph
langchain
langchain-groq
langchain_core
python-dotenv
```

Install all at once:

```bash
pip install -r requirements.txt
```

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
