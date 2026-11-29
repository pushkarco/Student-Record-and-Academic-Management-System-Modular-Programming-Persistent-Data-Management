# Function Library

| Function | Module | Purpose |
|---|---|---|
| add_student(students, student) | student_operations.py | Validate and add record |
| search_student(students, roll_number) | student_operations.py | Find record |
| update_student(students, roll_number, field, new_value) | student_operations.py | Update basic details |
| delete_student(students, roll_number) | student_operations.py | Delete record |
| calculate_average(student) | student_operations.py | Calculate marks average |
| calculate_grade(average) | student_operations.py | Return grade |
| calculate_attendance(student) | student_operations.py | Calculate attendance average |
| generate_report(student) | student_operations.py | Prepare report card text |
| load_data(file_path) | file_handler.py | Read JSON records |
| save_data(students, file_path) | file_handler.py | Write JSON records |
| save_report(student, reports_folder) | report_generator.py | Save report text file |

## Built-in Functions
- sum(): totals marks and attendance.
- len(): counts values.
- sorted(): sorts records.
- enumerate(): numbers displayed records.
