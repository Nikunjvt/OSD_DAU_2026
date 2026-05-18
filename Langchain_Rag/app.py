import streamlit as st
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langgraph.graph import StateGraph, START
from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from dotenv import load_dotenv

load_dotenv()

# ─── Page Config ───────────────────────────────────────────
st.set_page_config(
    page_title="NSIT Admission Assistant",
    page_icon="🎓",
    layout="centered"
)

# ─── Header ────────────────────────────────────────────────
st.markdown("""
    <div style='text-align:center; padding: 20px;
    background: linear-gradient(135deg, #1a237e, #283593);
    border-radius: 12px; margin-bottom: 20px;'>
        <h1 style='color:white; margin:0;'>🎓 NSIT Admission Assistant</h1>
        <p style='color:#c5cae9; margin:4px 0 0;'>Narnarayan Shastri Institute of Technology (NSIT-IFSCS)</p>
        <p style='color:#9fa8da; font-size:13px; margin:2px 0 0;'>Affiliated to National Forensic Sciences University (NFSU)</p>
        <p style='color:#7986cb; font-size:12px; margin:2px 0 0;'>📞 Admissions: +91-9825833001</p>
    </div>
""", unsafe_allow_html=True)

# ─── Force fresh tool binding on new browser session ───────
if "pipeline_loaded" not in st.session_state:
    st.cache_resource.clear()
    st.session_state.pipeline_loaded = True

# ─── Load pipeline (cached — runs only once per session) ───
@st.cache_resource
def load_pipeline():

    # Step 1: LLM
    llm = ChatGroq(model="llama-3.3-70b-versatile")

    # Step 2: Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Step 3: Load FAISS from saved file — instant, no rebuild
    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )
    print("✅ FAISS loaded from disk!")

    # Step 4: rag_tool with improved retrieval
    @tool
    def rag_tool(query: str) -> str:
        """
        Search the official admission documents of Narnarayan Shastri
        Institute of Technology (NSIT), affiliated to National Forensic
        Sciences University (NFSU).

        Use this tool for ALL questions about:
        - Programs: B.Sc-M.Sc Forensic Science (5yr), M.Sc Forensic Science,
          M.Sc Cyber Security, M.Sc Digital Forensics and Information Security,
          BBA-MBA (FA and FI) 5yr, B.Tech-M.Tech CS and E (CS)
        - Eligibility criteria and minimum percentage for each program
        - Admission criteria: CUET-UG, CUET-PG, JEE MAIN 2026 score requirements
        - Fees per semester for any program
        - Category-wise requirements: SC/ST/PwD/OBC(NCL)/EWS
        - Subject requirements for 10+2 or graduation
        - Any other admission-related query from the student

        ALWAYS call this tool first. Never answer from your own memory.
        """
        THRESHOLD = 1.8  # raised for table-heavy PDF

        results_with_scores = vectorstore.similarity_search_with_score(query, k=6)
        filtered = [(doc, score) for doc, score in results_with_scores if score < THRESHOLD]

        # Fallback: always return at least top 3 even if score is high
        if not filtered:
            filtered = results_with_scores[:3]

        output = ""
        for i, (doc, score) in enumerate(filtered):
            source = doc.metadata.get("source", "admission document")
            page = doc.metadata.get("page", 0)
            output += f"[Source: {source} | Page {int(page)+1} | Score: {round(score, 2)}]\n"
            output += doc.page_content.strip()
            output += "\n\n"

        return output

    # Step 5: Build graph
    tools = [rag_tool]
    llm_with_tools = llm.bind_tools(tools)

    SYSTEM_PROMPT = SystemMessage(content="""You are the official Admission Assistant for \
Narnarayan Shastri Institute of Technology (NSIT), \
affiliated to National Forensic Sciences University (NFSU), \
an Institute of National Importance under MHA, Govt. of India.

The admission document contains a TABLE with these columns:
- Program name
- Fees per semester (in rupees)
- Admission Criteria (entrance exam required)
- Eligibility Criteria (educational qualification required)

Programs available at NSIT for Academic Year 2026-27:
1. B.Sc-M.Sc Forensic Science (5 Year Integrated) — Fee: Rs.87,000/sem — CUET-UG 2026
2. M.Sc Forensic Science — Fee: Rs.87,000/sem — CUET-PG 2026
3. M.Sc Cyber Security — Fee: Rs.1,12,000/sem — CUET-PG 2026
4. M.Sc Digital Forensics and Information Security — Fee: Rs.1,12,000/sem — CUET-PG 2026
5. BBA-MBA FA and FI (5 Year Integrated) — Fee: Rs.75,000/sem — CUET-UG 2026
6. B.Tech-M.Tech CS and E (CS) — Fee: Rs.87,000/sem (sem 1-6), Rs.1,12,000/sem (sem 7-10) — JEE MAIN 2026

STRICT RULES — follow without exception:
1. ALWAYS call rag_tool before answering ANY question. No exceptions.
2. Answer ONLY using the exact content returned by rag_tool.
3. When asked about fees — always state the exact rupee amount per semester.
4. When asked about eligibility — state BOTH the entrance exam AND educational qualification.
5. When asked about all programs — list ALL 6 programs with their fees and entrance exams.
6. For SC/ST/PwD candidates — always mention relaxed percentage (50% instead of 55%).
7. If asked about management quota or anything NOT in the document respond:
   "This information is not mentioned in the current admission documents.
   Please contact NSIT admissions office directly at +91-9825833001 for this query."
8. If rag_tool returns no relevant content respond:
   "I'm sorry, I don't have that information in my knowledge base.
   Please contact the NSIT admissions office at +91-9825833001."
9. NEVER add disclaimers like 'criteria may vary' or 'please verify with institution'.
10. NEVER guess, assume, or use your own training knowledge.
11. Always be polite, concise and helpful.""")

    class ChatState(TypedDict):
        messages: Annotated[list[BaseMessage], add_messages]

    def chat_node(state: ChatState):
        messages = state["messages"]
        full_messages = [SYSTEM_PROMPT] + messages
        response = llm_with_tools.invoke(full_messages)
        return {"messages": [response]}

    tool_node = ToolNode(tools)
    graph = StateGraph(ChatState)
    graph.add_node("chat_node", chat_node)
    graph.add_node("tools", tool_node)
    graph.add_edge(START, "chat_node")
    graph.add_conditional_edges("chat_node", tools_condition)
    graph.add_edge("tools", "chat_node")
    chatbot = graph.compile()

    return chatbot

# ─── Load ──────────────────────────────────────────────────
with st.spinner("⏳ Loading assistant..."):
    chatbot = load_pipeline()

# ─── Sample Questions ──────────────────────────────────────
st.markdown("**💡 Click a sample question or type your own:**")
samples = [
    "Programs offered?",
    "M.Sc Cyber Security eligibility?",
    "BBA-MBA fee?",
    "B.Tech JEE requirement?",
    "SC/ST requirements?",
]
cols = st.columns(len(samples))
for i, q in enumerate(samples):
    if cols[i].button(q, key=f"s_{i}", use_container_width=True):
        st.session_state.selected_question = q

# ─── Chat History ──────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": (
            "Hello! 👋 I am the official NSIT Admission Assistant.\n\n"
            "I can help you with:\n"
            "- 📚 Programs offered at NSIT\n"
            "- ✅ Eligibility criteria for each program\n"
            "- 💰 Fee structure per semester\n"
            "- 📝 Admission criteria (CUET / JEE)\n"
            "- 🏷️ Category-wise requirements (SC/ST/OBC/EWS/PwD)\n\n"
            "Ask me anything! 😊"
        )
    }]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ─── Input ─────────────────────────────────────────────────
default_input = st.session_state.pop("selected_question", "")
user_input = st.chat_input("Type your question here...")

if not user_input and default_input:
    user_input = default_input

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = chatbot.invoke({
                    "messages": [HumanMessage(content=user_input)]
                })
                answer = result["messages"][-1].content

            except Exception as e:
                error_msg = str(e)
                if "tool call validation failed" in error_msg:
                    st.cache_resource.clear()
                    st.session_state.pipeline_loaded = False
                    answer = (
                        "⚠️ I encountered a technical issue with the tool binding.\n\n"
                        "Please click **🔄 Reload Assistant** button below and ask your question again."
                    )
                elif "rate_limit" in error_msg.lower():
                    answer = (
                        "⚠️ The AI service is temporarily busy (rate limit reached).\n\n"
                        "Please wait 10-15 seconds and try again."
                    )
                else:
                    answer = (
                        f"⚠️ Something went wrong. Please try again.\n\n"
                        f"If the issue persists, contact us at +91-9825833001."
                    )

        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

# ─── Reload button (shown always at bottom) ────────────────
st.divider()
col1, col2, col3 = st.columns([2, 1, 2])
with col2:
    if st.button("🔄 Reload", use_container_width=True):
        st.cache_resource.clear()
        st.session_state.clear()
        st.rerun()

# ─── Footer ────────────────────────────────────────────────
st.markdown("""
    <div style='text-align:center; padding: 10px; color: #9e9e9e; font-size: 12px;'>
        NSIT-IFSCS | Affiliated to NFSU | Institute of National Importance, MHA Govt. of India<br>
        📞 +91-9825833001 | 🌐 www.nsitifscs.ac.in
    </div>
""", unsafe_allow_html=True)