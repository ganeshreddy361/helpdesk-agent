"""MCP server exposing two helpdesk tools."""
import re
from pathlib import Path

from mcp.server.fastmcp import FastMCP

DOCS = Path(__file__).resolve().parent.parent / "data" / "policies.md"
TICKETS: list[dict] = []
mcp = FastMCP("helpdesk", port=9901)


@mcp.tool()
def search_policies(query: str) -> str:
    """Search company IT policies. Use for any policy question."""
    sections = [s.strip() for s in DOCS.read_text().split("## ") if s.strip()]
    words = set(re.findall(r"\w{3,}", query.lower()))
    scored = [(len(words & set(re.findall(r"\w{3,}", s.lower()))), s) for s in sections]
    best = [s for score, s in sorted(scored, reverse=True) if score > 0][:2]
    return "\n\n".join(best) or "No matching policy found."


@mcp.tool()
def create_ticket(summary: str) -> str:
    """Create an IT support ticket. Use only when the user asks for one."""
    ticket = {"id": f"IT-{len(TICKETS) + 1:04d}", "summary": summary}
    TICKETS.append(ticket)
    return f"Created ticket {ticket['id']}"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
