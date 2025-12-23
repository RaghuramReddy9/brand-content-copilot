import json
from uuid import uuid4
from pathlib import Path

# Resolve project root using pyproject.toml 
def get_project_root() -> Path:
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "pyproject.toml").exists():
            return parent
    raise RuntimeError("Project root not found")


PROJECT_ROOT = get_project_root()
LOG_DIR = PROJECT_ROOT / "data" / "logs"


def save_evaluation_record(record: dict) -> str:
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    record_id = str(uuid4())
    file_path = LOG_DIR / f"{record_id}.json"

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2)

    return record_id


def update_evaluation_record(record_id: str, updated_record: dict) -> None:
    file_path = LOG_DIR / f"{record_id}.json"

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(updated_record, f, indent=2)


def log_interaction(record: str) -> str:
    """
    High-level logging entry point.
    Saves a new evaluation record and returns its ID.
    """

    return save_evaluation_record(record)
