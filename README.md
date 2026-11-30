# Student Record and Academic Management System

**Project:** Student Record and Academic Management System – Modular Programming and Persistent Data Management

A modular, menu-driven Python application for registering students, managing academic records, persisting data and generating report cards.

## Features
- Register, search, update and delete student records
- Calculate average marks and grades
- Calculate average attendance
- Generate and save report cards
- Persist records in JSON format
- Validate input and handle common file errors

## Project Structure
```text
├── Source_Code/
│   ├── __init__.py
│   ├── main.py
│   ├── student_operations.py
│   ├── file_handler.py
│   └── report_generator.py
├── Student_Data/
│   └── students.json
├── Reports/
├── Documentation/
├── Screenshots/
├── Tests/
│   ├── __init__.py
│   └── test_student_operations.py
└── README.md
```

## Requirements
- Python 3
- No third-party packages required

## Run the Application
Open a terminal in the repository root and run:

```bash
python Source_Code/main.py
```

## Run Automated Tests
```bash
python -m unittest discover -s Tests -v
```

## Data and Reports
Student records are saved in `Student_Data/students.json`. Generated report cards are saved in `Reports/`. The repository starts with an empty student data file. Do not commit real or private student information.

## Grade Scale
The implemented scale is A+ (90–100), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99) and F (below 50). This is an implementation assumption because the assignment does not specify an official grade scale; replace it if your instructor provides one.

## Documentation
The `Documentation/` folder contains the functional design, algorithm design, flowcharts, pseudocode, function library, file handling implementation, exception handling report, testing report and project documentation. The `Screenshots/` folder contains execution evidence for the application and automated tests.
