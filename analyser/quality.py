import ast

from utils.gemini_client import ask_gemini


def analyze_quality(code: str, ast_summary: dict) -> dict:
    """
    Performs code quality analysis using AST and Gemini.
    """

    tree = ast.parse(code)

    issues = []
    recommendations = []

    # Check for missing function docstrings
    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            if ast.get_docstring(node) is None:
                issues.append(f"Function '{node.name}' has no docstring.")
                recommendations.append(
                    f"Add a docstring to '{node.name}'."
                )

        if isinstance(node, ast.ClassDef):

            if ast.get_docstring(node) is None:
                issues.append(f"Class '{node.name}' has no docstring.")
                recommendations.append(
                    f"Add a docstring to '{node.name}'."
                )

    prompt = f"""
You are a senior Python software engineer.

Review this Python code for:

1. Readability
2. Maintainability
3. Naming conventions
4. Documentation
5. Overall code quality

AST Summary:
{ast_summary}

Code:
{code}
"""

    ai_review = ask_gemini(prompt)

    score = max(0, 100 - len(issues) * 10)

    return {
        "quality_score": score,
        "issues": issues,
        "recommendations": recommendations,
        "ai_review": ai_review
    }