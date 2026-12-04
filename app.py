
import html
import matplotlib.pyplot as plt
import networkx as nx
import streamlit as st

from memory_monitor import get_monitoring_summary
from ai_insights_engine import generate_ai_insight
from ai_conflict_engine import analyse_memory_conflict
from ai_workflow_engine import analyse_workflow
from insights_engine import generate_memory_insights
from memory_graph import create_memory_graph
from local_ai_engine import ask_memorymesh_ai

from memory_engine import (
    save_memory,
    display_memories,
    get_current_memory,
    get_memory_history
)

from conflict_detector import detect_conflict
from resolution_engine import handle_conflict

from automation_engine import (
    generate_workflow,
    approve_workflow
)

from audit_logger import log_action, get_audit_logs


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MemoryMesh AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# PREMIUM LIGHT THEME
# ==========================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background: #F4F7FC;
    color: #172033;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* GLOBAL TEXT */

h1, h2, h3, h4, h5, h6 {
    color: #172554 !important;
    font-weight: 750 !important;
}

p, li, label, span {
    color: #334155;
}

[data-testid="stMarkdownContainer"] {
    color: #334155;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #DCE5F2;
}

[data-testid="stSidebar"] > div:first-child {
    background: #FFFFFF;
}

[data-testid="stSidebar"] * {
    color: #24324B;
}

[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
    color: #4F46E5 !important;
    font-weight: 700;
}

/* SIDEBAR SELECTBOX */

[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background: #F1F5FF !important;
    border: 1px solid #C7D2FE !important;
    border-radius: 10px !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] * {
    color: #172554 !important;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input {
    background: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    caret-color: #4F46E5 !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    opacity: 1 !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border: 1.5px solid #6366F1 !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,.12) !important;
}

/* CHAT INPUT */

div[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1.5px solid #A5B4FC !important;
    border-radius: 14px !important;
}

div[data-testid="stChatInput"] textarea,
.stChatInput textarea,
[data-testid="stChatInputTextArea"] textarea {
    background: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    caret-color: #4F46E5 !important;
    font-size: 16px !important;
    opacity: 1 !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* BUTTONS */

.stButton > button,
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(110deg, #4F46E5, #7C3AED) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.2rem !important;
    font-weight: 700 !important;
    transition: all .2s ease;
}

.stButton > button *,
[data-testid="stFormSubmitButton"] > button * {
    color: #FFFFFF !important;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(110deg, #4338CA, #6D28D9) !important;
    box-shadow: 0 5px 16px rgba(79,70,229,.2);
    transform: translateY(-1px);
}

/* METRICS */

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE5F2;
    border-radius: 15px;
    padding: 18px;
    box-shadow: 0 3px 12px rgba(15,23,42,.04);
}

[data-testid="stMetricLabel"] {
    color: #475569 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #3730A3 !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

/* SUCCESS, INFO AND WARNING */

[data-testid="stAlert"] {
    background: #FFFFFF !important;
    border-radius: 12px !important;
    border: 1px solid #CBD5E1 !important;
}

[data-testid="stAlert"] * {
    color: #172033 !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE5F2 !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #172554 !important;
    font-weight: 650 !important;
}

/* FORMS */

[data-testid="stForm"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE5F2 !important;
    border-radius: 15px !important;
    padding: 20px !important;
}

/* TABLES */

[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE5F2 !important;
    border-radius: 12px !important;
}

/* RADIO BUTTONS AND CHECKBOXES */

[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label {
    color: #172033 !important;
}

/* SELECTBOX */

div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] * {
    color: #172033 !important;
}

/* SLIDERS */

[data-testid="stSlider"] {
    color: #4F46E5 !important;
}

/* DIVIDERS */

hr {
    border-color: #DCE5F2 !important;
}

/* CUSTOM ANSWER CARD */

.answer-card {
    background: #FFFFFF;
    border: 1px solid #C7D2FE;
    border-left: 5px solid #4F46E5;
    border-radius: 14px;
    padding: 22px;
    margin-top: 12px;
    margin-bottom: 20px;
    box-shadow: 0 4px 15px rgba(15,23,42,.05);
    color: #172033 !important;
    font-size: 16px;
    line-height: 1.8;
    overflow-wrap: anywhere;
}

.answer-card * {
    color: #172033 !important;
}

/* AI CHAT MESSAGE */

[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 10px;
}

[data-testid="stChatMessage"] p {
    color: #172033 !important;
}

/* CUSTOM HERO */

.hero-card {
    background: linear-gradient(115deg, #312E81, #4F46E5, #2563EB);
    padding: 32px;
    border-radius: 20px;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(79,70,229,.15);
}

.hero-card h1 {
    color: #FFFFFF !important;
    font-size: 35px;
    margin-bottom: 10px;
}

.hero-card p {
    color: #EEF2FF !important;
    font-size: 15px;
}

/* CUSTOM SECTION CARD */

.section-card {
    background: #FFFFFF;
    border: 1px solid #DCE5F2;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
}

/* HIDE STREAMLIT FOOTER */

#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HELPER: DISPLAY READABLE ANSWER
# ==========================================

def show_answer(answer):

    safe_answer = html.escape(str(answer))
    safe_answer = safe_answer.replace("\n", "<br>")

    st.markdown(
        f"""
        <div class="answer-card">
            {safe_answer}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="
        padding: 24px 12px;
        text-align: center;
        background: linear-gradient(135deg,#312E81,#4F46E5,#2563EB);
        border-radius: 17px;
        margin-bottom: 25px;
    ">
        <div style="font-size:44px;">🧠</div>
        <div style="font-size:23px;font-weight:850;color:white;">
            MemoryMesh AI
        </div>
        <div style="font-size:10px;color:#E0E7FF;letter-spacing:1.5px;">
            INTELLIGENT MEMORY PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ✨ Navigation")

    page = st.selectbox(
        "Explore Platform",
        [
            "Dashboard",
            "Add Memory",
            "Conflict Detection",
            "Ask Memory",
            "Memory History",
            "Memory Graph",
            "Automation",
            "Audit Logs",
            "AI Assistant",
            "Smart Memory Insights",
            "Automatic Monitoring"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
    <div style="
        padding: 16px;
        background: #EEF2FF;
        border: 1px solid #C7D2FE;
        border-radius: 13px;
    ">
        <div style="color:#4338CA;font-weight:800;font-size:13px;">
            ✨ LOCAL AI ENGINE
        </div>
        <div style="font-size:13px;color:#334155;margin-top:8px;">
            Powered by Ollama
        </div>
        <div style="font-size:12px;color:#475569;">
            Model: Qwen 2.5 3B
        </div>
        <div style="font-size:12px;color:#15803D;margin-top:8px;">
            ● Local inference configured
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center;color:#94A3B8;font-size:10px;margin-top:28px;">
        MEMORYMESH AI · PROJECT EDITION
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 1. DASHBOARD
# ==========================================

if page == "Dashboard":

    memories = display_memories()
    monitoring = get_monitoring_summary()
    logs = get_audit_logs()

    total_memories = len(memories)

    active_memories = sum(
        m["status"] == "active" for m in memories
    )

    historical_memories = sum(
        m["status"] == "historical" for m in memories
    )

    st.markdown("""
    <div class="hero-card">
        <div style="color:#DBEAFE;font-size:11px;letter-spacing:2px;font-weight:800;">
            INTELLIGENT OPERATIONS PLATFORM
        </div>
        <h1>Welcome to MemoryMesh AI 🧠</h1>
        <p>
            Your intelligent memory ecosystem for conflict detection,
            AI-powered insights and approval-based workflow automation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 📊 System Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("🧠 Total Memories", total_memories)
    col2.metric("🟢 Active Memories", active_memories)
    col3.metric("📚 Historical Memories", historical_memories)
    col4.metric("⚠️ Monitoring Alerts", monitoring["total_alerts"])

    st.divider()

    st.markdown("## 🛡️ System Health")

    health_col, alert_col = st.columns([1.4, 1])

    with health_col:

        if monitoring["critical_alerts"] > 0:
            st.warning(
                f"{monitoring['critical_alerts']} warning(s) require attention."
            )
        else:
            st.success("No monitoring warnings currently detected.")

    with alert_col:

        st.info(
            f"{monitoring['information_alerts']} information alert(s)"
        )

    st.divider()

    st.markdown("## 🔎 Memory Explorer")

    search_col, filter_col = st.columns([3, 1])

    with search_col:

        search = st.text_input(
            "Search memories",
            placeholder="Search Server A, Python, Windows..."
        )

    with filter_col:

        status_filter = st.selectbox(
            "Memory Status",
            ["All", "active", "historical"]
        )

    filtered_memories = []

    for memory in memories:

        searchable_text = (
            str(memory["entity"]) + " " +
            str(memory["attribute"]) + " " +
            str(memory["value"])
        ).lower()

        matches_search = search.lower() in searchable_text

        matches_status = (
            status_filter == "All"
            or memory["status"] == status_filter
        )

        if matches_search and matches_status:
            filtered_memories.append(memory)

    if filtered_memories:

        st.dataframe(
            filtered_memories,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No matching memories found.")

    st.divider()

    st.markdown("## 🚨 Monitoring Centre")

    if monitoring["alerts"]:

        for index, alert in enumerate(
            monitoring["alerts"][:5],
            start=1
        ):

            with st.expander(f"{index}. {alert['title']}"):

                if alert["level"] == "WARNING":
                    st.warning(alert["message"])
                else:
                    st.info(alert["message"])

                st.write(
                    "**Recommended Action:**",
                    alert["action"]
                )

    else:
        st.success("No current monitoring alerts.")

    st.divider()

    st.markdown("## 📋 Recent System Activity")

    if logs:

        st.dataframe(
            logs,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No audit activity recorded yet.")

    st.markdown("""
    <div style="
        margin-top:32px;
        padding:18px;
        text-align:center;
        border-top:1px solid #DCE5F2;
        color:#64748B;
        font-size:11px;
    ">
        MEMORYMESH AI · INTELLIGENT MEMORY & AUTOMATION
        <br>
        Built with Python · Streamlit · Ollama · SQLite
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 2. ADD MEMORY
# ==========================================

elif page == "Add Memory":

    st.title("➕ Add New Memory")

    st.write(
        "Store new information in the MemoryMesh knowledge base."
    )

    with st.form("add_memory_form"):

        entity = st.text_input(
            "Entity",
            placeholder="Example: Server A"
        )

        attribute = st.text_input(
            "Attribute",
            placeholder="Example: Operating System"
        )

        value = st.text_input(
            "Value",
            placeholder="Example: Windows Server 2022"
        )

        source = st.text_input(
            "Source",
            placeholder="Example: IT Admin"
        )

        confidence = st.slider(
            "Confidence Level",
            min_value=0.0,
            max_value=1.0,
            value=0.9,
            step=0.05
        )

        submitted = st.form_submit_button("💾 Save Memory")

        if submitted:

            if entity and attribute and value and source:

                try:

                    save_memory(
                        entity,
                        attribute,
                        value,
                        source,
                        confidence
                    )

                    log_action(
                        "User",
                        "Added Memory",
                        f"{entity} - {attribute}: {value}"
                    )

                    st.success("Memory saved successfully!")

                except Exception as e:
                    st.error(f"Unable to save memory: {e}")

            else:
                st.warning("Please fill in all the fields.")

    st.divider()

    st.subheader("💡 Sample Memory")

    st.code("""
Entity: Server A
Attribute: Operating System
Value: Windows Server 2022
Source: IT Admin

Entity: Server A
Attribute: Location
Value: Bangalore
Source: IT Admin

Entity: Database X
Attribute: Version
Value: MySQL 8.0
Source: Database Admin
    """)


# ==========================================
# 3. CONFLICT DETECTION
# ==========================================

elif page == "Conflict Detection":

    st.title("⚠️ AI-Powered Conflict Detection")

    st.write(
        "Identify conflicting information and analyse it using the local AI engine."
    )

    entity = st.text_input("Entity", value="Server A")

    attribute = st.text_input(
        "Attribute",
        value="Operating System"
    )

    new_value = st.text_input(
        "New Value",
        value="Ubuntu 24.04"
    )

    source = st.text_input(
        "Source",
        value="System Admin"
    )

    if st.button("🔍 Detect Conflict"):

        conflict = detect_conflict(
            entity,
            attribute,
            new_value
        )

        if conflict:

            st.warning("A potential memory conflict has been detected!")

            st.write("**Entity:**", entity)
            st.write("**Attribute:**", attribute)
            st.write("**New Value:**", new_value)

            old_values = get_current_memory(
                entity,
                attribute
            )

            st.subheader("Existing Memory")

            st.write(old_values)

            st.subheader("🤖 AI Conflict Analysis")

            try:

                analysis = analyse_memory_conflict(
                    entity,
                    attribute,
                    old_values,
                    new_value,
                    source
                )

                show_answer(analysis)

            except Exception as e:
                st.error(f"AI analysis failed: {e}")

            st.subheader("👨‍💼 Human Approval")

            decision = st.radio(
                "Choose an action",
                ["Approve New Memory", "Reject New Memory"],
                horizontal=True
            )

            if st.button("Submit Decision"):

                if decision == "Approve New Memory":

                    handle_conflict(
                        entity,
                        attribute,
                        new_value,
                        source
                    )

                    log_action(
                        "Administrator",
                        "Approved Conflict Resolution",
                        f"{entity} - {attribute}: {new_value}"
                    )

                    st.success("New memory approved and updated!")

                else:

                    log_action(
                        "Administrator",
                        "Rejected Conflict Resolution",
                        f"{entity} - {attribute}: {new_value}"
                    )

                    st.warning(
                        "New memory rejected. Existing memory retained."
                    )

        else:

            st.success("No conflict detected!")

            st.write(
                "This information does not conflict with existing memory."
            )


# ==========================================
# 4. ASK MEMORY
# ==========================================

elif page == "Ask Memory":

    st.title("🔎 Ask MemoryMesh")

    st.write(
        "Ask questions about your stored memories using your local AI engine."
    )

    st.info(
        "Ask questions naturally. MemoryMesh AI will use the memories "
        "provided by your local AI engine."
    )

    question = st.text_input(
        "Enter your question",
        placeholder="Tell me everything about Server A..."
    )

    if st.button("🤖 Get Answer"):

        if question.strip():

            with st.spinner("MemoryMesh AI is searching your memories..."):

                try:

                    # Directly call the local AI engine.
                    # This avoids the old rule-based retrieval function.

                    answer = ask_memorymesh_ai(question)

                    st.subheader("📌 Retrieved Answer")

                    show_answer(answer)

                except Exception as e:

                    st.error(f"Unable to retrieve answer: {e}")

        else:
            st.warning("Please enter a question.")

    st.divider()

    st.subheader("💡 Try These Questions")

    questions = [
        "Tell me everything about Server A.",
        "Which software is running on Server A?",
        "What is the operating system of Server A?",
        "Where is Server A located?",
        "What is the previous Python version?",
        "What is the current version of Database X?",
        "What information is stored about Project Alpha?",
        "Which department does Employee 101 belong to?",
        "Summarise all the information about Server A.",
        "What changes have happened to Server A?"
    ]

    for q in questions:
        st.markdown(f"- {q}")


# ==========================================
# 5. MEMORY HISTORY
# ==========================================

elif page == "Memory History":

    st.title("📚 Memory History")

    st.write(
        "Explore previous and current versions of stored information."
    )

    entity = st.text_input(
        "Enter Entity",
        value="Server A"
    )

    attribute = st.text_input(
        "Enter Attribute",
        value="Operating System"
    )

    if st.button("View Memory History"):

        history = get_memory_history(
            entity,
            attribute
        )

        if history:

            st.subheader("📜 Version History")

            st.dataframe(
                history,
                width="stretch",
                hide_index=True
            )

        else:
            st.info("No historical records found.")

    st.divider()

    st.subheader("💡 Try These Examples")

    st.markdown("""
    - Show the complete history of Server A.
    - What was the previous operating system?
    - What is the latest operating system?
    - How many times has Server A been updated?
    """)


# ==========================================
# 6. MEMORY GRAPH
# ==========================================

elif page == "Memory Graph":

    st.title("🕸️ Memory Relationship Graph")

    st.write(
        "Visualise connections between entities, attributes and stored information."
    )

    if st.button("Generate Memory Graph"):

        try:

            graph = create_memory_graph()

            if graph:

                fig, ax = plt.subplots(figsize=(12, 8))

                pos = nx.spring_layout(
                    graph,
                    seed=42,
                    k=0.8
                )

                nx.draw(
                    graph,
                    pos,
                    with_labels=True,
                    node_size=2800,
                    node_color="#6366F1",
                    font_size=9,
                    font_weight="bold",
                    font_color="white",
                    edge_color="#94A3B8",
                    width=1.5,
                    ax=ax
                )

                fig.patch.set_facecolor("#FFFFFF")
                ax.set_facecolor("#FFFFFF")

                st.pyplot(fig)

                plt.close(fig)

            else:
                st.info("No memory relationships available yet.")

        except Exception as e:
            st.error(f"Unable to generate graph: {e}")

    st.divider()

    st.subheader("💡 Explore Your Memory Graph")

    st.markdown("""
    - Which entities are connected to Server A?
    - Show relationships between all stored memories.
    - Which entity has the most connections?
    - How are attributes connected to their entities?
    """)


# ==========================================
# 7. WORKFLOW AUTOMATION
# ==========================================

elif page == "Automation":

    st.title("⚙️ Intelligent Workflow Automation")

    st.write(
        "Generate AI-assisted workflows when stored information changes."
    )

    entity = st.text_input(
        "Entity",
        value="Server A"
    )

    attribute = st.text_input(
        "Attribute",
        value="Operating System"
    )

    old_value = st.text_input(
        "Current Value",
        value="Windows Server 2022"
    )

    new_value = st.text_input(
        "Proposed New Value",
        value="Ubuntu 24.04"
    )

    if st.button("🚀 Generate Workflow"):

        workflow = generate_workflow(
            entity,
            attribute,
            old_value,
            new_value
        )

        st.session_state["generated_workflow"] = workflow

        st.subheader("📋 Generated Workflow")

        st.write(workflow)

        st.subheader("🤖 AI Workflow Analysis")

        try:

            analysis = analyse_workflow(
                entity,
                attribute,
                old_value,
                new_value,
                workflow
            )

            show_answer(analysis)

        except Exception as e:
            st.error(f"AI workflow analysis failed: {e}")

    if "generated_workflow" in st.session_state:

        st.divider()

        st.subheader("👨‍💼 Human Approval")

        decision = st.radio(
            "Approve this workflow?",
            ["Approve", "Reject"],
            horizontal=True,
            key="workflow_decision"
        )

        if st.button("Submit Workflow Decision"):

            if decision == "Approve":

                approve_workflow(
                    st.session_state["generated_workflow"]
                )

                log_action(
                    "Administrator",
                    "Workflow Approved",
                    f"{entity} - {attribute}: {old_value} to {new_value}"
                )

                st.success("Workflow approved successfully!")

            else:

                log_action(
                    "Administrator",
                    "Workflow Rejected",
                    f"{entity} - {attribute}: {old_value} to {new_value}"
                )

                st.warning("Workflow rejected.")

    st.divider()

    st.subheader("💡 Try These Workflow Scenarios")

    st.markdown("""
    - Generate a workflow for changing Server A's operating system.
    - Create a database version upgrade workflow.
    - What tasks are required before an OS update?
    - What risks should be checked before deployment?
    - Generate a rollback plan for a failed update.
    """)


# ==========================================
# 8. AUDIT LOGS
# ==========================================

elif page == "Audit Logs":

    st.title("📋 System Audit Logs")

    st.write(
        "Track system activities, approvals, rejections and workflow decisions."
    )

    logs = get_audit_logs()

    if logs:

        st.dataframe(
            logs,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No audit logs available yet.")

    st.divider()

    st.subheader("💡 Explore Audit Activities")

    st.markdown("""
    - Show the latest system activities.
    - Which actions were performed by the administrator?
    - Show all conflict resolution activities.
    - Which workflows were approved?
    - Show the history of rejected workflows.
    """)


# ==========================================
# 9. AI ASSISTANT
# ==========================================

elif page == "AI Assistant":

    st.title("🤖 MemoryMesh AI Assistant")

    st.write(
        "Chat with your local AI assistant. It uses stored memories to answer questions."
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask MemoryMesh anything..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("MemoryMesh AI is thinking..."):

                try:

                    history = st.session_state.chat_history[:-1]

                    answer = ask_memorymesh_ai(
                        question,
                        history
                    )

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": str(answer)
                    })

                except Exception as e:

                    st.error(f"AI Assistant Error: {e}")

    if st.button("🗑️ Clear Conversation"):

        st.session_state.chat_history = []

        st.rerun()

    st.divider()

    st.subheader("💡 Questions to Ask Your AI Assistant")

    st.markdown("""
    - What information do you remember about Server A?
    - What was Server A's previous operating system?
    - What is the current status of Project Alpha?
    - Compare the old and new operating systems of Server A.
    - Summarise all the information stored about Database X.
    - What changes have happened in my memory database?
    """)


# ==========================================
# 10. SMART MEMORY INSIGHTS
# ==========================================

elif page == "Smart Memory Insights":

    st.title("💡 Smart Memory Insights")

    st.write(
        "Discover patterns, trends and useful information from stored memories."
    )

    if st.button("🔍 Generate Memory Insights"):

        try:

            insights = generate_memory_insights()

            if insights:

                for index, insight in enumerate(
                    insights,
                    start=1
                ):

                    st.subheader(f"Insight {index}")

                    show_answer(insight)

                    with st.expander("🤖 AI Explanation"):

                        try:

                            ai_explanation = generate_ai_insight(
                                insight
                            )

                            show_answer(ai_explanation)

                        except Exception as e:
                            st.error(f"AI explanation failed: {e}")

            else:

                st.info(
                    "No insights available. Add more memories first."
                )

        except Exception as e:
            st.error(f"Unable to generate insights: {e}")

    st.divider()

    st.subheader("💡 Questions to Explore")

    st.markdown("""
    - What patterns can you identify in my memories?
    - Which entities have the most stored information?
    - Are there any inconsistencies in the database?
    - What useful insights can be generated?
    - Which memories may need updating?
    """)


# ==========================================
# 11. AUTOMATIC MONITORING
# ==========================================

elif page == "Automatic Monitoring":

    st.title("🔍 Automatic Memory Monitoring")

    st.write(
        "Monitor memory health, identify issues and review system alerts."
    )

    try:

        monitoring = get_monitoring_summary()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Alerts",
            monitoring["total_alerts"]
        )

        col2.metric(
            "Critical Alerts",
            monitoring["critical_alerts"]
        )

        col3.metric(
            "Information Alerts",
            monitoring["information_alerts"]
        )

        st.divider()

        st.subheader("🚨 Monitoring Alerts")

        if monitoring["alerts"]:

            for index, alert in enumerate(
                monitoring["alerts"],
                start=1
            ):

                with st.expander(
                    f"{index}. {alert['title']}"
                ):

                    if alert["level"] == "WARNING":
                        st.warning(alert["message"])
                    else:
                        st.info(alert["message"])

                    st.write(
                        "**Recommended Action:**",
                        alert["action"]
                    )

        else:

            st.success("No monitoring issues detected.")

        st.divider()

        st.subheader("📊 Monitoring Summary")

        st.write(
            "The monitoring engine checks the memory database "
            "for potential issues and reports alerts."
        )

        if st.button("🔄 Refresh Monitoring"):
            st.rerun()

    except Exception as e:

        st.error(f"Monitoring error: {e}")
