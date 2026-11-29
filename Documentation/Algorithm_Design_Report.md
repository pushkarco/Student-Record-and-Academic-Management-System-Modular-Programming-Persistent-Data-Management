# Algorithm Design Report

## Registration
1. Start and accept student details.
2. Check roll number is non-empty and unique.
3. Accept subject marks and attendance.
4. Validate values are within 0–100.
5. Store record using roll number.
6. Save records to JSON and display confirmation.

## Search
1. Accept roll number.
2. Search the student dictionary.
3. Display record if found; otherwise display not found.

## Marks Average
1. Read subject marks.
2. If there are no marks, return 0.
3. Otherwise divide sum of marks by number of subjects.
4. Display average.

## Grade
1. Accept average and validate 0–100.
2. Compare against grade thresholds.
3. Return A+, A, B, C, D or F.

## Attendance
1. Read subject attendance values.
2. Return 0 if empty.
3. Otherwise calculate sum divided by count.

## Report Card
1. Search student record.
2. If missing, display error.
3. Calculate average, grade and attendance.
4. Prepare report text and save in Reports folder.

## Update
1. Search by roll number.
2. Validate selected field and new value.
3. Update record and save JSON.

## Delete
1. Search by roll number.
2. Delete if present and save JSON.
3. Otherwise display record-not-found.
