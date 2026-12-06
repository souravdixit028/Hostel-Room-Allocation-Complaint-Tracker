"""Core classes for Hostel Room Allocation & Complaint Tracker."""
from datetime import date

class HostelError(Exception):
    """Base exception for hostel application errors."""

class RoomUnavailableError(HostelError):
    pass

class StudentNotFoundError(HostelError):
    pass

class ComplaintNotFoundError(HostelError):
    pass

class InvalidRollNumberError(HostelError):
    pass


class Room:
    def __init__(self, room_no, block, capacity, occupants=None):
        self.room_no = str(room_no)
        self.block = str(block)
        self.capacity = int(capacity)
        self.occupants = list(occupants or [])

    @property
    def available_beds(self):
        return max(0, self.capacity - len(self.occupants))

    def allocate(self, roll_no):
        if self.available_beds <= 0:
            raise RoomUnavailableError(f"Room {self.room_no} is full.")
        if roll_no in self.occupants:
            raise RoomUnavailableError("Student is already allocated to this room.")
        self.occupants.append(roll_no)

    def to_dict(self):
        return {"room_no": self.room_no, "block": self.block,
                "capacity": self.capacity, "occupants": self.occupants}


class Student:
    def __init__(self, roll_no, name, course, year, room_no=""):
        self._roll_no = str(roll_no).strip()
        self._name = str(name).strip()
        self._course = str(course).strip()
        self._year = int(year)
        self._room_no = str(room_no).strip()

    @property
    def roll_no(self):
        return self._roll_no

    @property
    def name(self):
        return self._name

    @property
    def room_no(self):
        return self._room_no

    @room_no.setter
    def room_no(self, value):
        self._room_no = str(value).strip()

    def role(self):
        return "Hostel Resident"

    def to_dict(self):
        return {"roll_no": self._roll_no, "name": self._name,
                "course": self._course, "year": self._year,
                "room_no": self._room_no}


class UGStudent(Student):
    """Child class demonstrates inheritance and method overriding."""
    def role(self):
        return "Undergraduate Resident"


class Complaint:
    def __init__(self, complaint_id, roll_no, category, description,
                 priority, block, status="Open", created_on=None,
                 resolved_on=""):
        self.complaint_id = str(complaint_id)
        self.roll_no = str(roll_no)
        self.category = str(category)
        self.description = str(description)
        self.priority = str(priority).title()
        self.block = str(block)
        self.status = str(status)
        self.created_on = str(created_on or date.today().isoformat())
        self.resolved_on = str(resolved_on or "")

    def response_sla(self):
        return "Standard"

    def to_dict(self):
        return {"complaint_id": self.complaint_id, "roll_no": self.roll_no,
                "category": self.category, "description": self.description,
                "priority": self.priority, "block": self.block,
                "status": self.status, "created_on": self.created_on,
                "resolved_on": self.resolved_on}


class UrgentComplaint(Complaint):
    """Polymorphic child class for high-priority complaints."""
    def response_sla(self):
        return "Urgent - target response within 24 hours"
