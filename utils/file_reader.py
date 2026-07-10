from pathlib import Path


def read_python_file(file_path: str) -> str:
    """
    Reads a Python source file and returns its contents.

    Args:
        file_path (str): Path to the Python file.

    Returns:
        str: Source code.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"{file_path} not found.")

    if path.suffix != ".py":
        raise ValueError("Only Python (.py) files are allowed.")

    return path.read_text(encoding="utf-8")