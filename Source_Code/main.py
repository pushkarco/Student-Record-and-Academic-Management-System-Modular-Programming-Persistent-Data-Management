"""Main menu of the Student Record Management System."""
from pathlib import Path
from student_operations import (
    add_student, search_student, update_student, delete_student,
    calculate_average, calculate_grade, generate_report
)
from file_handler import load_data, save_data
from report_generator import save_report

PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_FOLDER / "Student_Data" / "students.json"
REPORTS_FOLDER = PROJECT_FOLDER / "Reports"


def read_percentage(message):
    """Read a number from 0 to 100."""
    value = float(input(message))
    if not 0 <= value <= 100:
        raise ValueError("Enter a value between 0 and 100.")
    return value


def register_student(students):
    roll = input("Enter roll number: ").strip()
    registration = input("Enter registration number: ").strip()
    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    marks = {}
    attendance = {}
    count = int(input("How many subjects? "))
    if count <= 0:
        raise ValueError("Enter at least one subject.")

    for number in range(count):
        subject = input(f"Subject {number + 1} name: ").strip()
        if not subject or subject in marks:
            raise ValueError("Subject name cannot be empty or repeated.")
        marks[subject] = read_percentage(f"Marks in {subject}: ")
        attendance[subject] = read_percentage(
            f"Attendance percentage in {subject}: "
        )

    student = {
        "roll_number": roll,
        "registration_number": registration,
        "name": name,
        "department": department,
        "email": email,
        "address": address,
        "marks": marks,
        "attendance": attendance
    }
    add_student(students, student)
    save_data(students, DATA_FILE)
    print("Student registered and saved successfully.")


def show_student(student):
    print("\nStudent Details")
    print("----------------")
    for key, value in student.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def main():
    try:
        students = load_data(DATA_FILE)
    except (OSError, ValueError) as error:
        print("Unable to load student data:", error)
        students = {}

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Register Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Calculate Average and Grade")
        print("6. Generate Report Card")
        print("7. Display All Students")
        print("8. Save Records")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                register_student(students)

            elif choice == "2":
                roll = input("Enter roll number: ")
                student = search_student(students, roll)
                if student:
                    show_student(student)
                else:
                    print("Student record not found.")

            elif choice == "3":
                roll = input("Enter roll number: ")
                field = input("Field (name/department/email/address): ").strip().lower()
                value = input("Enter new value: ")
                update_student(students, roll, field, value)
                save_data(students, DATA_FILE)
                print("Student record updated.")

            elif choice == "4":
                roll = input("Enter roll number: ")
                if delete_student(students, roll):
                    save_data(students, DATA_FILE)
                    print("Student record deleted.")
                else:
                    print("Student record not found.")

            elif choice == "5":
                roll = input("Enter roll number: ")
                student = search_student(students, roll)
                if student:
                    average = calculate_average(student)
                    print(f"Average: {average:.2f}")
                    print("Grade:", calculate_grade(average))
                else:
                    print("Student record not found.")

            elif choice == "6":
                roll = input("Enter roll number: ")
                student = search_student(students, roll)
                if student:
                    path = save_report(student, REPORTS_FOLDER)
                    print(generate_report(student))
                    print("Report saved at:", path)
                else:
                    print("Student record not found.")

            elif choice == "7":
                if not students:
                    print("No student records available.")
                else:
                    for number, student in enumerate(
                        sorted(students.values(), key=lambda item: item["name"]), start=1
                    ):
                        print(f"\n{number}. {student['name']} ({student['roll_number']})")

            elif choice == "8":
                save_data(students, DATA_FILE)
                print("All records saved.")

            elif choice == "9":
                save_data(students, DATA_FILE)
                print("Records saved. Exiting application.")
                break

            else:
                print("Invalid menu choice. Select a number from 1 to 9.")

        except ValueError as error:
            print("Invalid input:", error)
        except KeyError as error:
            print("Record error:", error)
        except (OSError, TypeError) as error:
            print("Operation could not be completed:", error)


if __name__ == "__main__":
    main()
