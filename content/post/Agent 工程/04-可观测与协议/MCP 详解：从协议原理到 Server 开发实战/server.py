from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

app = MCPServer("release-desk")


@app.resource("docs://release/rules")
def rules() -> str:
    return "存在未关闭的 P0 时暂停发布。"


@app.tool()
def list_blockers(version: str) -> list[str]:
    """按完整版本号查询未关闭的 P0 工单编号。"""
    tickets = {"1.8.0": ["BUG-42"], "1.8.1": []}
    if version not in tickets:
        raise ToolError("版本不存在，请核对版本号")
    return tickets[version]


@app.prompt()
def review(version: str) -> str:
    return f"根据发布规则和工单，判断 {version} 能否发布，并列出依据。"


if __name__ == "__main__":
    app.run()
