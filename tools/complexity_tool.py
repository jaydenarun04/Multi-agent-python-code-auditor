from analyser.complexity import analyze_complexity


def complexity_tool(code, ast_summary):
    """
    Calls the Complexity Analyzer.
    """
    return analyze_complexity(code, ast_summary)