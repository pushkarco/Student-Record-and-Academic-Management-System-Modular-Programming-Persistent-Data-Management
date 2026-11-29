# Testing Report

Run automated tests from the project root:

```bash
python -m unittest discover -s Tests -v
```

| ID | Test | Expected result |
|---|---|---|
| TC01 | Add valid student | Record added |
| TC02 | Add duplicate roll | ValueError |
| TC03 | Marks above 100 | ValueError |
| TC04 | Search existing roll | Correct record |
| TC05 | Update student | Field updated |
| TC06 | Update missing roll | KeyError |
| TC07 | Delete existing roll | Record removed |
| TC08 | Average of 80 and 90 | 85 |
| TC09 | Grade at 90 | A+ |
| TC10 | Attendance of 85 and 95 | 90 |
| TC11 | Save and load JSON | Record restored |
| TC12 | Load missing file | Empty data created |
| TC13 | Generate report | Report contains student and results |
| TC14 | Save report | Text file created |

Record the actual test output and execution date after running the suite in your environment. Do not claim manual tests passed unless performed.
