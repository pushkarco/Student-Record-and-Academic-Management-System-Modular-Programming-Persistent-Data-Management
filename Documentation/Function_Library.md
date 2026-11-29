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

The current implementation uses:

- `sum()`: totals marks and attendance values.
- `len()`: counts marks and attendance values.
- `sorted()`: orders student records by roll number before saving.
- `enumerate()`: not currently used after removing the unrequested display-all menu operation.

The assignment lists `max()`, `min()`, `zip()` and `enumerate()` as examples of built-in functions. These examples are not separate required system features, so they have not been added artificially where they do not serve the specified operations.
