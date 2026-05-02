from langgraph.graph import StateGraph, END
from typing import TypedDict

from rag import get_context
from serp_tool import search_serp
from llm import ask_llm


# ---------------- STATE ----------------
class State(TypedDict):
    question: str
    context: str
    answer: str
    route: str


# ---------------- ROUTER NODE ----------------
def router(state):
    q = state["question"].lower()

    if "debales" in q:
        route = "rag"
    else:
        route = "serp"

    return {**state, "route": route}


# ---------------- RAG NODE ----------------
def rag_node(state, db):
    context = get_context(db, state["question"])
    return {**state, "context": context}


# ---------------- SERP NODE ----------------
def serp_node(state):
    context = search_serp(state["question"])
    return {**state, "context": context}


# ---------------- FINAL GENERATION NODE ----------------
def generate(state):
    prompt = f"""
Answer using context:

{state['context']}

Question:
{state['question']}
"""

    answer = ask_llm(prompt)
    return {**state, "answer": answer}


# ---------------- ROUTE DECIDER ----------------
def decide_route(state):
    return state["route"]


# ---------------- BUILD GRAPH ----------------
def build_graph(db):
    graph = StateGraph(State)

    graph.add_node("router", router)
    graph.add_node("rag", lambda s: rag_node(s, db))
    graph.add_node("serp", serp_node)
    graph.add_node("generate", generate)

    graph.set_entry_point("router")

    graph.add_conditional_edges(
        "router",
        decide_route,
        {
            "rag": "rag",
            "serp": "serp"
        }
    )

    graph.add_edge("rag", "generate")
    graph.add_edge("serp", "generate")
    graph.add_edge("generate", END)

    return graph.compile()