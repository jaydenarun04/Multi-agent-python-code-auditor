import re

from utils.gemini_client import ask_gemini


def analyze_security(code: str, ast_summary: dict) -> dict:
    """
    Performs static security analysis and AI-assisted review.
    """

    issues = []
    recommendations = []

    # ---------- Static Checks ----------

    if "eval(" in code:
        issues.append("Use of eval() detected.")
        recommendations.append("Avoid eval(); use safer alternatives.")

    if "exec(" in code:
        issues.append("Use of exec() detected.")
        recommendations.append("Avoid exec(); it can execute arbitrary code.")

    if "os.system(" in code:
        issues.append("Use of os.system() detected.")
        recommendations.append("Prefer subprocess.run() with proper argument handling.")

    if "subprocess.Popen(" in code:
        issues.append("subprocess.Popen() detected.")
        recommendations.append("Validate all user inputs before execution.")

    # Hardcoded password detection
    password_pattern = r'password\s*=\s*["\'].*["\']'

    if re.search(password_pattern, code, re.IGNORECASE):
        issues.append("Possible hardcoded password detected.")
        recommendations.append("Store secrets in environment variables.")

    # ---------- AI Analysis ----------

    prompt = f"""
You are a cybersecurity expert.

Analyze the following Python code.

AST Summary:
{ast_summary}

Code:
{code}

Return:
1. Security issues.
2. Risk level.
3. Best practices.
4. Recommendations.
"""

    ai_review = ask_gemini(prompt)

    score = max(0, 100 - (len(issues) * 20))

    return {
        "security_score": score,
        "issues": issues,
        "recommendations": recommendations,
        "ai_review": ai_review
    }