from radon.complexity import cc_visit

from utils.gemini_client import ask_gemini


def analyze_complexity(code: str, ast_summary: dict) -> dict:
    """
    Performs cyclomatic complexity analysis using Radon and Gemini.
    """

    complexity_results = cc_visit(code)

    functions = []

    total_complexity = 0

    for item in complexity_results:

        functions.append({
            "function_name": item.name,
            "complexity": item.complexity,
            "rank": item.letter
        })

        total_complexity += item.complexity

    average_complexity = (
        total_complexity / len(functions)
        if functions else 0
    )

    prompt = f"""
You are a senior Python software architect.

Analyze the following complexity report.

AST Summary:
{ast_summary}

Complexity Report:
{functions}

Suggest improvements to reduce complexity and improve maintainability.
"""

    ai_review = ask_gemini(prompt)

    return {
        "average_complexity": round(average_complexity, 2),
        "functions": functions,
        "ai_review": ai_review
    }