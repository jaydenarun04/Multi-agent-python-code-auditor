from analyser.security import analyze_security

def security_tool(code, ast_summary):
    return analyze_security(code, ast_summary)