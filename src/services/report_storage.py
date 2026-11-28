
import json
import base64
import uuid
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
REPORTS_FILE = DATA_DIR / "report_logs.json"


def get_reports():
    """Load all saved diagnostic reports."""
    if not REPORTS_FILE.exists():
        return []

    try:
        with REPORTS_FILE.open("r", encoding="utf-8") as file:
            reports = json.load(file)

        return sorted(
            reports,
            key=lambda report: report["generated_at"],
            reverse=True,
        )

    except (json.JSONDecodeError, OSError):
        return []


def save_report(title, markdown, pdf):
    """Save a generated diagnostic report."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    reports = get_reports()

    report = {
        "id": str(uuid.uuid4()),
        "title": title,
        "markdown": markdown,
        "pdf": base64.b64encode(pdf).decode("ascii"),
        "generated_at": datetime.now().astimezone().isoformat(
            timespec="seconds"
        ),
    }

    reports.insert(0, report)

    temporary_file = REPORTS_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(reports, file, ensure_ascii=False, indent=2)

    temporary_file.replace(REPORTS_FILE)

    return report


def get_report_pdf(report):
    """Convert a saved PDF back into downloadable bytes."""
    return base64.b64decode(report["pdf"])
