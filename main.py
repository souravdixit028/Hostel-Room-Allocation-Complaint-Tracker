"""Main menu application: Hostel Room Allocation & Complaint Tracker."""
from models import Student, UGStudent, Complaint, UrgentComplaint, RoomUnavailableError, StudentNotFoundError, ComplaintNotFoundError, InvalidRollNumberError
from storage import (ensure_data_files, load_students, save_students, load_rooms,
                     save_rooms, load_complaints, save_complaints)
from analysis import run_analysis

def pause():
    input("\nPress Enter to continue...")

def find_student(roll_no, students):
    for s in students:
        if s["roll_no"].lower() == roll_no.lower():
            return s
    raise StudentNotFoundError(f"No student found with roll number {roll_no}.")

def add_student():
    students = load_students()
    roll = input("Enter roll number: ").strip().upper()
    if not roll or any(s["roll_no"] == roll for s in students):
        raise InvalidRollNumberError("Roll number is empty or already exists.")
    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip() or "B.Tech CSE"
    try:
        year = int(input("Enter year (1-4): "))
        if year not in range(1, 5):
            raise ValueError
    except ValueError:
        print("Invalid year. Enter a number from 1 to 4.")
        return
    student = UGStudent(roll, name, course, year)
    students.append(student.to_dict())
    save_students(students)
    print(f"Student {student.name} added successfully.")

def list_students():
    students = load_students()
    if not students:
        print("No students registered.")
        return
    print(f"\n{'ROLL NO':<12}{'NAME':<22}{'COURSE':<16}{'YEAR':<8}{'ROOM':<10}")
    print("-" * 68)
    for s in students:
        print(f"{s['roll_no']:<12}{s['name']:<22}{s['course']:<16}{s['year']:<8}{s['room_no'] or 'Not allocated':<10}")

def allocate_room():
    students = load_students()
    roll = input("Enter student roll number: ").strip().upper()
    student = find_student(roll, students)
    if student["room_no"]:
        print(f"Student already has room {student['room_no']}.")
        return
    rooms = load_rooms()
    available = [r for r in rooms if r.available_beds > 0]
    if not available:
        print("No rooms currently have an available bed.")
        return
    print("\nAvailable rooms:")
    for r in available:
        print(f"{r.room_no} | Block {r.block} | Beds available: {r.available_beds}")
    room_no = input("Choose room number: ").strip().upper()
    room = next((r for r in rooms if r.room_no.upper() == room_no), None)
    if room is None:
        print("Room not found.")
        return
    room.allocate(roll)
    student["room_no"] = room.room_no
    save_rooms(rooms); save_students(students)
    print(f"Room {room.room_no} allocated to {roll}.")

def show_rooms():
    print("\nROOM STATUS")
    for r in load_rooms():
        print(f"Room {r.room_no:<8} Block {r.block} | Occupied {len(r.occupants)}/{r.capacity} | Available {r.available_beds}")

def register_complaint():
    students = load_students()
    roll = input("Student roll number: ").strip().upper()
    student = find_student(roll, students)
    categories = ["Electrical", "Plumbing", "Cleaning", "Furniture", "Internet", "Water"]
    print("Categories:", ", ".join(categories))
    category = input("Complaint category: ").strip().title()
    if category not in categories:
        print("Invalid category.")
        return
    description = input("Describe the issue: ").strip() or f"{category} issue reported"
    priority = input("Priority (Low/Medium/High): ").strip().title()
    if priority not in ["Low", "Medium", "High"]:
        print("Invalid priority.")
        return
    complaints = load_complaints()
    number = len(complaints) + 1
    block = "Unassigned"
    if student["room_no"]:
        room = next((r for r in load_rooms() if r.room_no == student["room_no"]), None)
        if room: block = room.block
    obj_cls = UrgentComplaint if priority == "High" else Complaint
    obj = obj_cls(f"CMP{number:03d}", roll, category, description, priority, block)
    complaints.append(obj.to_dict())
    save_complaints(complaints)
    print(f"Complaint {obj.complaint_id} registered. {obj.response_sla()}.")

def list_complaints():
    complaints = load_complaints()
    if not complaints:
        print("No complaints recorded.")
        return
    print(f"\n{'ID':<10}{'ROLL':<12}{'CATEGORY':<14}{'PRIORITY':<10}{'STATUS':<15}{'BLOCK':<8}")
    print("-" * 69)
    for c in complaints:
        print(f"{c['complaint_id']:<10}{c['roll_no']:<12}{c['category']:<14}{c['priority']:<10}{c['status']:<15}{c['block']:<8}")

def update_status():
    complaints = load_complaints()
    cid = input("Enter complaint ID: ").strip().upper()
    item = next((c for c in complaints if c["complaint_id"].upper() == cid), None)
    if item is None:
        raise ComplaintNotFoundError(f"Complaint {cid} not found.")
    print("1. Open  2. In-progress  3. Resolved")
    choice = input("Select new status: ").strip()
    mapping = {"1": "Open", "2": "In-Progress", "3": "Resolved"}
    if choice not in mapping:
        print("Invalid status choice.")
        return
    item["status"] = mapping[choice]
    if item["status"] == "Resolved":
        from datetime import date
        item["resolved_on"] = date.today().isoformat()
    else:
        item["resolved_on"] = ""
    save_complaints(complaints)
    print(f"{cid} status updated to {item['status']}.")

def priority_sort():
    complaints = load_complaints()
    rank = {"High": 1, "Medium": 2, "Low": 3}
    ordered = sorted(complaints, key=lambda c: (rank.get(c["priority"], 4), c["created_on"]))
    print("\nCOMPLAINTS SORTED BY PRIORITY")
    for c in ordered[:20]:
        print(f"{c['complaint_id']} | {c['priority']:<6} | {c['category']:<12} | {c['status']}")

def recursive_count(items):
    """Recursive function: counts all items in a list."""
    if not items:
        return 0
    return 1 + recursive_count(items[1:])

def search_complaints():
    complaints = load_complaints()
    keyword = input("Search by roll number, category or complaint ID: ").strip().lower()
    # List comprehension used to filter matching complaints.
    matches = [c for c in complaints if keyword in c["roll_no"].lower()
               or keyword in c["category"].lower()
               or keyword in c["complaint_id"].lower()]
    print(f"Found {recursive_count(matches)} matching complaint(s).")
    for c in matches:
        print(f"{c['complaint_id']} | {c['roll_no']} | {c['category']} | {c['status']}")

def analytics():
    summary = run_analysis()
    print("\n" + summary)
    print(f"Charts and insights saved in: outputs/")

def menu():
    print("""
========== HOSTEL ROOM & COMPLAINT TRACKER ==========
1. Add student
2. View students
3. Allocate room
4. View room status
5. Register complaint
6. View complaints
7. Update complaint status
8. View complaints sorted by priority
9. Search complaints
10. Run analytics and generate charts
0. Exit
=====================================================
""")

def main():
    ensure_data_files()
    while True:
        menu()
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1": add_student()
            elif choice == "2": list_students()
            elif choice == "3": allocate_room()
            elif choice == "4": show_rooms()
            elif choice == "5": register_complaint()
            elif choice == "6": list_complaints()
            elif choice == "7": update_status()
            elif choice == "8": priority_sort()
            elif choice == "9": search_complaints()
            elif choice == "10": analytics()
            elif choice == "0":
                print("Thank you for using Hostel Tracker.")
                break
            else:
                print("Invalid choice. Please select 0-10.")
                continue
        except (ValueError, InvalidRollNumberError, StudentNotFoundError,
                ComplaintNotFoundError, RoomUnavailableError) as error:
            print(f"Error: {error}")
        pause()

if __name__ == "__main__":
    main()
