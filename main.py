import json

from utils.file_reader import read_python_file
from utils.ast_parser import parse_python_code
from utils.json_handler import save_json

from mcp_local.client import run_tool


print("\n" + "=" * 60)
print("          PYTHON CODE AUDITOR (MCP)")
print("=" * 60)

# ----------------------------------------------------
# Read Source
# ----------------------------------------------------

code = read_python_file("sample_code/good.py")
print("✓ Source file loaded")

ast_summary = parse_python_code(code)
print("✓ AST parsing completed")

print("\nAST SUMMARY")
print("-" * 60)
print(json.dumps(ast_summary, indent=4))


# ----------------------------------------------------
# Security
# ----------------------------------------------------

print("\nRunning Security Analysis...")
security = json.loads(
    run_tool(
        "security",
        {
            "code": code,
            "ast_summary": ast_summary,
        },
    )
)

# ----------------------------------------------------
# Quality
# ----------------------------------------------------

print("Running Quality Analysis...")
quality = json.loads(
    run_tool(
        "quality",
        {
            "code": code,
            "ast_summary": ast_summary,
        },
    )
)

# ----------------------------------------------------
# Complexity
# ----------------------------------------------------

print("Running Complexity Analysis...")
complexity = json.loads(
    run_tool(
        "complexity",
        {
            "code": code,
            "ast_summary": ast_summary,
        },
    )
)

# ----------------------------------------------------
# Summary
# ----------------------------------------------------

print("Generating Final Summary...")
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

# ----------------------------------------------------
# Save Report
# ----------------------------------------------------

report = {
    "security": security,
    "quality": quality,
    "complexity": complexity,
    "summary": summary,
}

save_json(report, "results/good_report.json")

# ----------------------------------------------------
# Console Output
# ----------------------------------------------------

print("\n" + "=" * 60)
print("SECURITY")
print("=" * 60)
print(f"Score : {security.get('security_score','N/A')}")
print(f"Issues: {len(security.get('issues', []))}")

if security.get("issues"):
    for issue in security["issues"]:
        print(f"• {issue}")

print("\n" + "=" * 60)
print("QUALITY")
print("=" * 60)
print(f"Score : {quality.get('quality_score','N/A')}")

for issue in quality.get("issues", []):
    print(f"• {issue}")

print("\n" + "=" * 60)
print("COMPLEXITY")
print("=" * 60)
print(f"Average Complexity : {complexity.get('average_complexity')}")

for func in complexity.get("functions", []):
    print(
        f"• {func['function_name']} | "
        f"Complexity: {func['complexity']} | "
        f"Rank: {func['rank']}"
    )

print("\n" + "=" * 60)
print("FINAL SUMMARY")
print("=" * 60)

print(summary.get("summary", ""))

print("\nReport saved successfully.")
print("Location: results/good_report.json")

print("=" * 60)
print("AUDIT COMPLETED")
print("=" * 60)