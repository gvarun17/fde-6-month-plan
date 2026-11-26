"""LangGraph basics without an LLM: routing, checkpoints and a human-approval interrupt."""
import sqlite3
from typing import Literal, TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    question: str
    intent: str
    answer: str
    ticket_id: int | None


def classify(state: State) -> State:
    q = state["question"].lower()
    if "ticket" in q or "broken" in q:
        return {"intent": "ticket"}
    if "order" in q:
        return {"intent": "order"}
    return {"intent": "policy"}


def route(state: State) -> Literal["order_agent", "policy_agent", "ticket_agent"]:
    return {"order": "order_agent", "policy": "policy_agent", "ticket": "ticket_agent"}[state["intent"]]


def order_agent(state: State) -> State:
    return {"answer": "Order 42 was Delivered on 2025-12-04 (Standard)."}


def policy_agent(state: State) -> State:
    return {"answer": "Furniture can be returned within 14 days [returns-policy.md]."}


def ticket_agent(state: State) -> State:
    decision = interrupt({"action": "create_ticket", "order_id": 42, "priority": "P2"})
    if decision == "approve":
        return {"ticket_id": 1001, "answer": "Ticket 1001 created for order 42."}
    return {"ticket_id": None, "answer": "OK, no ticket was created."}


def build(checkpointer):
    g = StateGraph(State)
    g.add_node("classify", classify)
    g.add_node("order_agent", order_agent)
    g.add_node("policy_agent", policy_agent)
    g.add_node("ticket_agent", ticket_agent)
    g.add_edge(START, "classify")
    g.add_conditional_edges("classify", route)
    for n in ("order_agent", "policy_agent", "ticket_agent"):
        g.add_edge(n, END)
    return g.compile(checkpointer=checkpointer)


if __name__ == "__main__":
    saver = SqliteSaver(sqlite3.connect("checkpoints.db", check_same_thread=False))
    app = build(saver)
    print(app.invoke({"question": "Where is order 42?"}, {"configurable": {"thread_id": "t1"}})["answer"])
    print(app.invoke({"question": "Can I return a chair?"}, {"configurable": {"thread_id": "t2"}})["answer"])
    cfg = {"configurable": {"thread_id": "t3"}}
    first = app.invoke({"question": "Open a ticket, order 42 is broken"}, cfg)
    print("paused:", first["__interrupt__"][0].value)
    print("next node:", app.get_state(cfg).next)
    done = app.invoke(Command(resume="approve"), cfg)
    print(done["answer"], done["ticket_id"])
