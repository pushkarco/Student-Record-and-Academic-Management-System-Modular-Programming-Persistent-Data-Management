# Testing Report

## Automated Test Execution

Run from the repository root:

```bash
python -m unittest discover -s Tests -v
```

The automated test file contains unit-level checks and a file-based CRUD integration sequence. The expected outcomes are listed below. **Execution result (30 November 2026):** The 17 automated tests in `Tests/test_student_operations.py` were executed against the repository's current student operations, file handler, report generator and test code. Result: **17 tests passed, 0 failures, 0 errors**. A separate command-line smoke test also completed student registration, search, average/grade calculation, report-card generation and saving. A second application run successfully loaded the saved student record. The update and delete operations were verified by automated tests.

| ID | Test | Expected result | Testing category |
|---|---|---|---|
| TC01 | Add valid student and search | Correct record is returned | Unit |
| TC02 | Add duplicate roll number | ValueError is raised | Exception |
| TC03 | Add marks above 100 | ValueError is raised | Boundary / Exception |
| TC04 | Update existing student | Selected field is updated | Unit |
| TC05 | Update missing student | KeyError is raised | Exception |
| TC06 | Delete existing student | Record is removed | Unit |
| TC07 | Calculate average for 80 and 90 | Average is 85 | Unit |
| TC08 | Calculate grade at 90, 50 and 49.9 | A+, D and F are returned | Boundary |
| TC09 | Calculate attendance for 85 and 95 | Average attendance is 90 | Unit |
| TC10 | Marks and attendance at 0 and 100 | Values are accepted | Boundary |
| TC11 | Attendance above 100 | ValueError is raised | Boundary / Exception |
| TC12 | Grade average above 100 | ValueError is raised | Boundary / Exception |
| TC13 | Save and reload JSON records | Student record is restored | File |
| TC14 | Load a missing data file | Empty JSON data file is created | File / Exception |
| TC15 | Read malformed JSON | ValueError is raised | File / Exception |
| TC16 | Create and read report card file | Report file contains report heading | File / Module |
| TC17 | Add, save, reload, update, save, reload and delete | Changes persist through each file operation | Integration |

## Testing Activities Required by the Assignment

- **Unit testing:** test individual student operations and calculations.
- **Module testing:** test the student operations, file handler and report generator through their public functions.
- **File testing:** test JSON save/load, missing file handling and report file creation.
- **Exception testing:** test duplicate records, missing records, invalid values and malformed JSON.
- **Boundary testing:** test percentage values at 0 and 100, plus values outside the permitted range.
- **Integration testing:** test the sequence of adding, saving, loading, updating and deleting a student using a temporary data file.
- **Debugging:** run the application and test suite, inspect any traceback or incorrect output, correct the cause and rerun the affected tests.

## Manual Verification Still Required

Run the program and verify the menu, registration, search, update, delete, save/load after restarting the application, report-card generation and recovery after invalid menu/input values. Capture genuine screenshots of these operations for the Screenshots deliverable. Do not use sample or fabricated execution screenshots.
