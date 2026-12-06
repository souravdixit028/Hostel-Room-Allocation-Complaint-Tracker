"""Generate 75 realistic sample records for demonstration and evaluation."""
import random
from datetime import date, timedelta
from storage import ensure_data_files, save_students, save_complaints, save_rooms, load_rooms
from models import Room

random.seed(101)
ensure_data_files()
blocks = ["A", "B", "C"]
room_numbers = [("A-101","A"),("A-102","A"),("A-103","A"),
                ("B-201","B"),("B-202","B"),("B-203","B"),
                ("C-301","C"),("C-302","C"),("C-303","C")]
rooms = [Room(no, block, 3 if no[-1] != "3" else 2) for no, block in room_numbers]
students = []
for i in range(1, 76):
    room = rooms[(i-1) % len(rooms)]
    if room.available_beds:
        room.allocate(f"STU{i:03d}")
    students.append({
        "roll_no": f"STU{i:03d}", "name": f"Student {i:02d}",
        "course": "B.Tech CSE", "year": random.choice([1, 2]),
        "room_no": room.room_no
    })
save_students(students)
save_rooms(rooms)

categories = ["Electrical", "Plumbing", "Cleaning", "Furniture", "Internet", "Water"]
priorities = ["Low", "Medium", "High"]
statuses = ["Open", "In-Progress", "Resolved"]
descriptions = {
    "Electrical": "Light or fan needs attention",
    "Plumbing": "Tap or washroom repair required",
    "Cleaning": "Common area cleaning required",
    "Furniture": "Desk or bed repair required",
    "Internet": "Wi-Fi connectivity issue",
    "Water": "Water supply issue"
}
complaints = []
start = date.today() - timedelta(days=180)
for i in range(1, 76):
    category = random.choice(categories)
    created = start + timedelta(days=random.randint(0, 175))
    status = random.choices(statuses, weights=[25, 25, 50])[0]
    resolved = ""
    if status == "Resolved":
        resolved = (created + timedelta(days=random.randint(1, 8))).isoformat()
    complaints.append({
        "complaint_id": f"CMP{i:03d}", "roll_no": f"STU{random.randint(1,75):03d}",
        "category": category, "description": descriptions[category],
        "priority": random.choice(priorities), "block": random.choice(blocks),
        "status": status, "created_on": created.isoformat(),
        "resolved_on": resolved
    })
save_complaints(complaints)
print("Generated 75 student records and 75 complaint records.")
