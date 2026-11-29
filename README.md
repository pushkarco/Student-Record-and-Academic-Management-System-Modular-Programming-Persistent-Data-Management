# Student Record and Academic Management System

**Project:** Student Record and Academic Management System – Modular Programming and Persistent Data Management

This project is a modular, menu-driven Python application for registering students, managing academic records, saving information permanently and generating report cards.

## Features
- Register, search, update and delete student records
- Calculate average marks and grades
- Calculate average attendance
- Generate and save report cards
- Save and load records using JSON
- Handle invalid input and common file errors

## Project Structure
```text
Student_Record_and_Academic_Management_System/
├── Source_Code/
├── Student_Data/
├── Reports/
├── Documentation/
├── Tests/
├── Screenshots/
└── README.md
```

## Run the Application
Python 3 is required. No third-party packages are needed.

```bash
python Source_Code/main.py
```

## Run Automated Tests
```bash
python -m unittest discover -s Tests -v
```

## Important Notes
The grade scale used in this project is A+ (90+), A (80+), B (70+), C (60+), D (50+) and F (below 50). The assignment does not specify an official scale, so confirm this with your instructor if required.

Student records are saved in `Student_Data/students.json`. Report cards are saved in `Reports/`.

See the `Documentation/` folder for the functional design, algorithms, flowcharts, pseudocode, function library, file handling, exception handling and testing details.
