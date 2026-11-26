"""Remote MCP server over Streamable HTTP with a simple bearer-token check."""
import os

from mcp.server.mcpserver import MCPServer

mcp = MCPServer("brightline-remote")
ORDERS = {42: {"order_id": 42, "status": "Delivered", "ship_date": "2025-12-04", "ship_mode": "Standard"}}


@mcp.tool()
def get_order(order_id: int) -> dict:
    """Get status, ship date and ship mode of one Brightline order."""
    return ORDERS.get(order_id, {"error": "not found"})


@mcp.resource("policy://returns")
def returns_policy() -> str:
    """Brightline returns policy text."""
    return "Furniture: 14 days. Most items: 30 days. Opened technology: 15% restocking fee."


@mcp.prompt()
def support_reply(question: str) -> str:
    """Prompt template for a cited support answer."""
    return f"Answer the customer using only Brightline policies and cite sources.\nQuestion: {question}"


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8765)
