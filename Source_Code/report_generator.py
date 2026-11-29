"""Save student report cards as text files."""
import re
from pathlib import Path
from student_operations import generate_report

def save_report(student, reports_folder):
    folder = Path(reports_folder)
    folder.mkdir(parents=True, exist_ok=True)
    roll = re.sub(r"[^A-Za-z0-9_-]", "_", str(student.get("roll_number", "student")))
    path = folder / f"report_{roll}.txt"
    path.write_text(generate_report(student), encoding="utf-8")
    return path
