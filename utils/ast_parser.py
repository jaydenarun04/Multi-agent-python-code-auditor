import ast


def parse_python_code(code: str) -> dict:
    """
    Parses Python code into an AST and extracts basic metrics.
    """

    tree = ast.parse(code)

    summary = {
        "functions": 0,
        "classes": 0,
        "imports": 0,
        "loops": 0,
        "ifs": 0,
        "try_blocks": 0
    }

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            summary["functions"] += 1

        elif isinstance(node, ast.ClassDef):
            summary["classes"] += 1

        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            summary["imports"] += 1

        elif isinstance(node, (ast.For, ast.While)):
            summary["loops"] += 1

        elif isinstance(node, ast.If):
            summary["ifs"] += 1

        elif isinstance(node, ast.Try):
            summary["try_blocks"] += 1

    return summary