from analyser.summary import generate_summary


def summary_tool(security_report,
                 quality_report,
                 complexity_report):
    """
    Calls the Summary Analyzer.
    """
    return generate_summary(
        security_report,
        quality_report,
        complexity_report
    )