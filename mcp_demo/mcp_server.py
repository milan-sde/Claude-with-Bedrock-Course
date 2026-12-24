from pydantic import Field
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("DocumentServer")

docs = {
    "plan.md": "The project starts in January. Priya leads it. Budget is 50000 rupees.",
    "report.txt": "Sales grew 12 percent. Support tickets fell by 30 percent.",
}

# ---- Tools ----
@mcp.tool(description="Read the contents of a document.")
def read_doc(doc_id: str = Field(description="Document name, e.g. plan.md")) -> str:
    if doc_id not in docs:
        raise ValueError(f"No document called {doc_id}")
    return docs[doc_id]

@mcp.tool(description="Replace text inside a document.")
def edit_doc(doc_id: str, old_text: str, new_text: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"No document called {doc_id}")
    if old_text not in docs[doc_id]:
        raise ValueError("old_text was not found")
    docs[doc_id] = docs[doc_id].replace(old_text, new_text)
    return "Updated"

# ---- Resources ----
@mcp.resource("docs://documents", mime_type="application/json")
def list_docs() -> list[str]:
    return list(docs)

@mcp.resource("docs://documents/{doc_id}", mime_type="text/plain")
def get_doc(doc_id: str) -> str:
    return docs[doc_id]

# ---- Prompts ----
@mcp.prompt(description="Rewrite a document as Markdown.")
def format_doc(doc_id: str) -> str:
    return (f"Read the document '{doc_id}' using your tools, then show it "
            "rewritten in clean Markdown with a heading and bullet points.")

if __name__ == "__main__":
    mcp.run()          # talks over stdio (keyboard in, screen out)
