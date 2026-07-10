from analyser.quality import analyze_quality


def quality_tool(code, ast_summary):
    """
    Calls the Quality Analyzer.
    """
    return analyze_quality(code, ast_summary)