
from typing import TypedDict

from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama


class AgentState(TypedDict):
    task: str
    answer: str


def execute_task(state: AgentState) -> dict:
    """Execute the user's task using a local Ollama model."""

    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0.2,
    )

    response = llm.invoke([
        (
            "system",
            "You are an intelligent AI assistant inside a multi-agent "
            "orchestration platform. Provide accurate, structured and "
            "helpful answers. Explain technical topics clearly."
        ),
        ("human", state["task"]),
    ])

    return {"answer": response.content}


def build_agent():
    """Construct and compile the LangGraph workflow."""

    workflow = StateGraph(AgentState)

    workflow.add_node("execute_task", execute_task)

    workflow.set_entry_point("execute_task")
    workflow.add_edge("execute_task", END)

    return workflow.compile()


def run_agent(task: str) -> str:
    """Run the agent and return its response."""

    if not task.strip():
        raise ValueError("Task cannot be empty.")

    agent = build_agent()

    result = agent.invoke({
        "task": task,
        "answer": "",
    })

    return result["answer"]

