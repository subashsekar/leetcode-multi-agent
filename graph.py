from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator
from langchain_ollama import ChatOllama
from agents.scraper import create_scraper_agent
from agents.planner import create_planner_agent
from agents.coder import create_coder_agent
from agents.evaluator import create_evaluator_agent
from agents.teacher import create_teacher_agent


class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next: str
    step: int


# Fixed pipeline: each problem flows through these agents once, in order.
PIPELINE = ["scraper", "planner", "coder", "evaluator", "teacher"]


# ================== Ollama Configuration ==================
llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0.3,
    num_ctx=8192,
    num_predict=1024,
    # base_url="http://localhost:11434"  # default
)

# Create all agents
scraper = create_scraper_agent(llm)
planner = create_planner_agent(llm)
coder = create_coder_agent(llm)
evaluator = create_evaluator_agent(llm)
teacher = create_teacher_agent(llm)


def supervisor_node(state: AgentState):
    # Deterministic routing: no LLM call here. The pipeline order is fixed,
    # so we just advance a step counter and finish after the last agent.
    # This avoids an extra LLM round-trip per hop and prevents infinite loops.
    step = state.get("step", 0)

    if step < len(PIPELINE):
        return {"next": PIPELINE[step], "step": step + 1}

    return {"next": END}


# Build the graph
def create_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("scraper", scraper)
    workflow.add_node("planner", planner)
    workflow.add_node("coder", coder)
    workflow.add_node("evaluator", evaluator)
    workflow.add_node("teacher", teacher)
    workflow.add_node("supervisor", supervisor_node)

    workflow.set_entry_point("supervisor")

    workflow.add_conditional_edges(
        "supervisor",
        lambda x: x["next"],
        {
            "scraper": "scraper",
            "planner": "planner",
            "coder": "coder",
            "evaluator": "evaluator",
            "teacher": "teacher",
            END: END
        }
    )

    # Return to supervisor after each agent
    for agent in ["scraper", "planner", "coder", "evaluator", "teacher"]:
        workflow.add_edge(agent, "supervisor")

    return workflow.compile()
