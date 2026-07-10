from utils.gemini_client import ask_gemini


def generate_summary(
    security_report: dict,
    quality_report: dict,
    complexity_report: dict
) -> dict:
    """
    Generates the final audit summary using Gemini.
    """

    prompt = f"""
You are an expert software auditor.

Generate a professional audit report.

Security Report:
{security_report}

Quality Report:
{quality_report}

Complexity Report:
{complexity_report}

Include:

1. Overall code quality
2. Overall security
3. Complexity assessment
4. Major strengths
5. Weaknesses
6. Final recommendations
7. Overall score out of 100
"""

    final_summary = ask_gemini(prompt)

    return {
        "summary": final_summary
    }