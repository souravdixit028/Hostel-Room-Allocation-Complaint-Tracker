"""CSV/JSON persistence helpers."""
import csv, json
from pathlib import Path
from models import Room

DATA_DIR = Path(__file__).parent / "data"
STUDENTS_FILE = DATA_DIR / "students.csv"
COMPLAINTS_FILE = DATA_DIR / "complaints.csv"
ROOMS_FILE = DATA_DIR / "rooms.json"

STUDENT_FIELDS = ["roll_no", "name", "course", "year", "room_no"]
COMPLAINT_FIELDS = ["complaint_id", "roll_no", "category", "description",
                    "priority", "block", "status", "created_on", "resolved_on"]

def ensure_data_files():
    DATA_DIR.mkdir(exist_ok=True)
    if not STUDENTS_FILE.exists():
        write_rows(STUDENTS_FILE, STUDENT_FIELDS, [])
    if not COMPLAINTS_FILE.exists():
        write_rows(COMPLAINTS_FILE, COMPLAINT_FIELDS, [])
    if not ROOMS_FILE.exists():
        save_rooms([
            Room(f"A-{101+i}", "A", 3) for i in range(10)
        ] + [
            Room(f"B-{201+i}", "B", 3) for i in range(10)
        ] + [
            Room(f"C-{301+i}", "C", 3) for i in range(10)
        ])

def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_rows(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def save_students(rows):
    write_rows(STUDENTS_FILE, STUDENT_FIELDS, rows)

def load_students():
    return read_rows(STUDENTS_FILE)

def save_complaints(rows):
    write_rows(COMPLAINTS_FILE, COMPLAINT_FIELDS, rows)

def load_complaints():
    return read_rows(COMPLAINTS_FILE)

def load_rooms():
    with open(ROOMS_FILE, encoding="utf-8") as f:
        raw = json.load(f)
    return [Room(x["room_no"], x["block"], x["capacity"], x.get("occupants", []))
            for x in raw]

def save_rooms(rooms):
    with open(ROOMS_FILE, "w", encoding="utf-8") as f:
        json.dump([r.to_dict() for r in rooms], f, indent=4)
