import streamlit as st
import requests

st.set_page_config(
    page_title="Agent Orchestration System",
    page_icon="??",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("?? Agent Orchestration System")
st.caption("Multi-Agent Intelligence | Persistent Memory | Human-in-the-Loop")

# Backend connection
try:
    response = requests.get(f"{API_URL}/health", timeout=3)
    response.raise_for_status()
    backend_online = True
    backend_data = response.json()
except requests.RequestException:
    backend_online = False
    backend_data = {}

# System metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Backend",
    "ONLINE" if backend_online else "OFFLINE"
)
col2.metric("Active Agents", "0")
col3.metric("Tasks Completed", "0")
col4.metric("Pending Approvals", "0")

st.divider()

# Components
st.subheader("System Components")

components = {
    "FastAPI Backend": "Online" if backend_online else "Offline",
    "OpenAI Provider": "Not initialized",
    "Anthropic Provider": "Not initialized",
    "PostgreSQL": "Not connected",
    "ChromaDB": "Not connected",
    "Redis": "Not connected",
    "Celery Workers": "Not initialized",
}

for name, status in components.items():
    st.write(f"**{name}:** {status}")

st.divider()

# Agent workspace
st.subheader("Agent Workspace")

user_request = st.text_area(
    "Enter your task",
    placeholder="Example: Research centrifugal pump fault detection..."
)

if st.button("Submit Task", type="primary"):
    if user_request.strip():
        st.info(
            "Dashboard initialized. Agent execution will be implemented in the next development phase."
        )
    else:
        st.warning("Please enter a task.")

st.caption("Agent Orchestration System | Development Version 0.1.0")
