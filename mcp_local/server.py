from mcp.server.fastmcp import FastMCP

from tools.security_tool import security_tool
from tools.quality_tool import quality_tool
from tools.complexity_tool import complexity_tool
from tools.summary_tool import summary_tool

# Create MCP Server
mcp = FastMCP("Python Code Auditor")


@mcp.tool()
def security(code: str, ast_summary: dict):
    """
    Run security analysis.
    """
    return security_tool(code, ast_summary)


@mcp.tool()
def quality(code: str, ast_summary: dict):
    """
    Run code quality analysis.
    """
    return quality_tool(code, ast_summary)


@mcp.tool()
def complexity(code: str, ast_summary: dict):
    """
    Run complexity analysis.
    """
    return complexity_tool(code, ast_summary)


@mcp.tool()
def summary(
    security_report: dict,
    quality_report: dict,
    complexity_report: dict,
):
    """
    Generate the final report.
    """
    return summary_tool(
        security_report,
        quality_report,
        complexity_report,
    )


if __name__ == "__main__":
    mcp.run()