# Pseudocode Document

## ADD STUDENT
```
BEGIN
 INPUT student details
 IF roll number is empty OR already exists
   DISPLAY error
 ELSE
   INPUT subject names, marks and attendance
   VALIDATE marks and attendance from 0 to 100
   STORE student record
   SAVE records
   DISPLAY success
 END IF
END
```

## SEARCH STUDENT
```
BEGIN
 INPUT roll number
 SEARCH student records
 IF record is found
   DISPLAY student details
 ELSE
   DISPLAY record not found
 END IF
END
```

## UPDATE STUDENT
```
BEGIN
 INPUT roll number
 SEARCH student record
 IF record is not found
   DISPLAY error
 ELSE
   INPUT field and new value
   VALIDATE field and value
   UPDATE student record
   SAVE records
 END IF
END
```

## DELETE STUDENT
```
BEGIN
 INPUT roll number
 IF record exists
   DELETE record
   SAVE records
 ELSE
   DISPLAY record not found
 END IF
END
```

## CALCULATE AVERAGE MARKS
```
BEGIN
 READ subject marks
 IF number of marks is zero
   RETURN 0
 ELSE
   RETURN SUM(marks) / number of marks
 END IF
END
```

## CALCULATE GRADE
```
BEGIN
 INPUT average marks
 IF average is outside 0 to 100
   DISPLAY invalid average
 ELSE IF average >= 90 RETURN A+
 ELSE IF average >= 80 RETURN A
 ELSE IF average >= 70 RETURN B
 ELSE IF average >= 60 RETURN C
 ELSE IF average >= 50 RETURN D
 ELSE RETURN F
END
```

## CALCULATE ATTENDANCE
```
BEGIN
 READ subject attendance percentages
 IF number of attendance values is zero
   RETURN 0
 ELSE
   RETURN SUM(attendance) / number of attendance values
 END IF
END
```

## GENERATE REPORT
```
BEGIN
 INPUT roll number
 SEARCH student record
 IF record is not found
   DISPLAY record not found
 ELSE
   CALCULATE average marks
   GENERATE grade
   CALCULATE average attendance
   PREPARE report with student details, marks and results
   SAVE report card in Reports folder
   DISPLAY report
 END IF
END
```

## SAVE DATA
```
BEGIN
 CONVERT student records to a list
 WRITE list to temporary JSON file
 IF writing succeeds
   REPLACE existing data file with temporary file
 ELSE
   HANDLE file error
 END IF
END
```

## LOAD DATA
```
BEGIN
 CHECK whether student data file exists
 IF file does not exist
   CREATE empty JSON file
   RETURN empty student records
 ELSE
   READ and parse JSON file
   VALIDATE data structure and roll numbers
   BUILD student records indexed by roll number
   RETURN student records
 END IF
END
```
