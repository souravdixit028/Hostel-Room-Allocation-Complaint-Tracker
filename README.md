# Hostel Room Allocation & Complaint Tracker (CSE101)

A menu-driven Python mini-project for CSE101 Programming for Problem Solving Using Python.

## Features
- Student registration and room allocation
- Room capacity and availability tracking
- Complaint registration and status workflow
- Priority sorting and complaint search
- CSV/JSON persistence
- Pandas + NumPy analysis and four Matplotlib charts
- 75 sample student records and 75 sample complaints

## Setup (Windows)
1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open Command Prompt/Terminal in this folder.
4. Install dependencies:
   `python -m pip install -r requirements.txt`
5. Start the application:
   `python main.py`

If you want to regenerate the sample data, run:
`python generate_data.py`

## Setup (Linux/macOS)
Run:
`python3 -m pip install -r requirements.txt`
`python3 main.py`

## Analytics
Choose menu option 10. Charts and `insights_summary.txt` are saved in `outputs/`.

## Data files
- `data/students.csv`
- `data/rooms.json`
- `data/complaints.csv`

The application updates these files as you use it. Make a backup before regenerating sample data.

## Unit-wise mapping
See `docs/Unit_Wise_Mapping.md` and `docs/Flowchart_and_Class_Diagram.md`.

## Viva preparation
See `docs/Viva_Questions.md`.
