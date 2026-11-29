# Project Documentation

## Overview
A modular, menu-driven Python application for managing student details, marks, attendance and report cards.

## Project Structure
```text
Student-Record-and-Academic-Management-System/
├── Source_Code/
│   ├── main.py
│   ├── student_operations.py
│   ├── file_handler.py
│   └── report_generator.py
├── Student_Data/
│   └── students.json
├── Reports/
├── Documentation/
├── Tests/
└── README.md
```

The Screenshots folder will contain genuine execution screenshots when they are captured.

## Requirements
Python 3. No third-party packages are required.

## Run the Application
```bash
python Source_Code/main.py
```

## Run Automated Tests
```bash
python -m unittest discover -s Tests -v
```

## Student Data
Each student record includes roll number, registration number, name, department, email, address, subject marks and subject attendance. Records are stored in `Student_Data/students.json`.

## Report Cards
Generated report cards are saved as text files in `Reports/`.

## Implementation Assumptions
- Roll numbers are unique.
- Marks and attendance are percentages from 0 to 100.
- Average marks and average attendance use arithmetic means.
- Grade scale: A+ (90–100), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99), F (below 50). The assignment does not specify an official grade scale, so this is an implementation assumption.
