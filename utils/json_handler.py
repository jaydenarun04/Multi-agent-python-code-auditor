import json
from pathlib import Path


def save_json(data: dict, output_file: str) -> None:
    """
    Save a dictionary as a JSON file.

    Example:
        save_json(report, "results/good_report.json")
    """

    output_path = Path(output_file)

    # Create parent folders automatically
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"\n✅ JSON report saved successfully!")
    print(f"Location: {output_path}")