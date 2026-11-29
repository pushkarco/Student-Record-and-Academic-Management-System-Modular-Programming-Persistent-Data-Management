# Function Library

| Function | Module | Purpose |
|---|---|---|
| add_student(students, student) | student_operations.py | Validate and add a student record |
| search_student(students, roll_number) | student_operations.py | Find a student record |
| update_student(students, roll_number, field, new_value) | student_operations.py | Update student details |
| delete_student(students, roll_number) | student_operations.py | Delete a student record |
| calculate_average(student) | student_operations.py | Calculate average marks |
| calculate_grade(average) | student_operations.py | Return the grade for an average |
| calculate_attendance(student) | student_operations.py | Calculate average attendance |
| generate_report(student) | student_operations.py | Prepare report card text |
| load_data(file_path) | file_handler.py | Read and validate JSON records |
| save_data(students, file_path) | file_handler.py | Save records in JSON format |
| save_report(student, reports_folder) | report_generator.py | Save a report card text file |

## Python Built-in Functions

The implementation uses these built-in functions:

- `sum()`: totals marks and attendance values.
- `len()`: counts marks and attendance values.
- `sorted()`: orders student records before saving.
- `enumerate()`: available for numbering items when iterating.
  
The assignment also gives `max()`, `min()` and `zip()` as examples. They are not required to be forced into the current operations; the project uses built-ins where they serve the implemented requirements.
