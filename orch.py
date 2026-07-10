import json

from utils.file_reader import read_python_file
from utils.ast_parser import parse_python_code
from mcp_local.client import run_tool


def orchestrate(file_path: str):
    # Read source code
    code = read_python_file(file_path)

    # Generate AST summary
    ast_summary = parse_python_code(code)

    # ---------------- SECURITY ----------------
    security = json.loads(
        run_tool(
            "security",
            {
                "code": code,
                "ast_summary": ast_summary,
            },
        )
    )

    print("\n========== SECURITY ==========")
    print(json.dumps(security, indent=4))

    # ---------------- QUALITY ----------------
    quality = json.loads(
        run_tool(
            "quality",
            {
                "code": code,
                "ast_summary": ast_summary,
            },
        )
    )

    print("\n========== QUALITY ==========")
    print(json.dumps(quality, indent=4))

    # ---------------- COMPLEXITY ----------------
    complexity = json.loads(
        run_tool(
            "complexity",
            {
                "code": code,
                "ast_summary": ast_summary,
            },
        )
    )

    print("\n========== COMPLEXITY ==========")
    print(json.dumps(complexity, indent=4))

    # ---------------- SUMMARY ----------------
    summary = json.loads(
        run_tool(
            "summary",
            {
                "security_report": security,
                "quality_report": quality,
                "complexity_report": complexity,
            },
        )
    )

    print("\n========== SUMMARY ==========")
    print(json.dumps(summary, indent=4))

    # ---------------- FINAL REPORT ----------------
    report = {
        "security": security,
        "quality": quality,
        "complexity": complexity,
        "summary": summary,
    }

    print("\n========== FINAL REPORT ==========")
    print(json.dumps(report, indent=4))

    return report


if __name__ == "__main__":
    orchestrate("sample_code/good.py")