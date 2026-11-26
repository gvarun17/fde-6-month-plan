# Week 18 · Day 2 (Tuesday) — LLM node with tools inside a graph

**Goal:** Add a tool-calling LLM step with the ToolNode pattern.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier. Use `qwen2.5:7b` (or another tool-capable model) in Ollama.

## Steps

1. `pip install langchain-ollama`.

2. Define tools with the `@tool` decorator from `langchain_core.tools`: `get_order(order_id: int)` (read-only SQLite, as in week 10) and `search_policy(query: str)` (your hybrid retriever).

3. Build the graph:
   ```python
   from typing import Annotated, TypedDict
   from langchain_ollama import ChatOllama
   from langgraph.graph import StateGraph, START, END
   from langgraph.graph.message import add_messages
   from langgraph.prebuilt import ToolNode, tools_condition

   class State(TypedDict):
       messages: Annotated[list, add_messages]

   llm = ChatOllama(model="qwen2.5:7b", temperature=0).bind_tools([get_order, search_policy])

   def assistant(state: State):
       return {"messages": [llm.invoke(state["messages"])]}

   g = StateGraph(State)
   g.add_node("assistant", assistant)
   g.add_node("tools", ToolNode([get_order, search_policy]))
   g.add_edge(START, "assistant")
   g.add_conditional_edges("assistant", tools_condition)
   g.add_edge("tools", "assistant")
   app = g.compile()
   ```

4. Add a system message with Brightline's rules (cite sources, refuse out of scope). Ask: "Order 42 arrived damaged; can I return it free?"

5. Limit loops: pass `{"recursion_limit": 8}` in the config and handle the error with a safe message.

## Check that it works

```bash
python tool_graph.py "Order 42 arrived damaged; can I return it free?"
```

**Expected result:** The trace shows `get_order` and `search_policy` tool calls, and the answer says damaged items get a full refund and a free label, with a citation.

**Done when:** The graph calls tools, loops back to the model, and stops within the recursion limit.

[← Back to week 18](../README.md)
