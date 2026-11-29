# Project Documentation

## Overview
A command-line Python application for managing student details, marks, attendance and report cards.

## Structure
```text
Student_Record_and_Academic_Management_System/
├── Source_Code/
│   ├── main.py
│   ├── student_operations.py
│   ├── file_handler.py
│   └── report_generator.py
├── Student_Data/students.json
├── Reports/
├── Documentation/
├── Tests/
├── Screenshots/
└── README.md
```

## Requirements
Python 3. No third-party packages are required.

## Run
```bash
python Source_Code/main.py
```

## Test
```bash
python -m unittest discover -s Tests -v
```

## Data
Each student record includes roll number, registration number, name, department, email, address, subject marks and subject attendance.

## Limitations
- Command-line interface only.
- Grade thresholds are an implementation assumption; use official institutional thresholds if provided.
- Attendance is an arithmetic average across subjects.
- No authentication or role-based access is included.

## Future Scope
A graphical interface, database storage, authentication and PDF report cards can be added later.
