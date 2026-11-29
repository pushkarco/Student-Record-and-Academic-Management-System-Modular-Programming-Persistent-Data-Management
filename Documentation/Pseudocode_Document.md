# Pseudocode Document

## ADD STUDENT
```
BEGIN
 INPUT student details
 IF roll number empty OR already exists
   DISPLAY error
 ELSE
   INPUT subject marks and attendance
   VALIDATE each value from 0 to 100
   STORE student using roll number
   SAVE records
   DISPLAY success
 END IF
END
```

## SEARCH STUDENT
```
BEGIN
 INPUT roll number
 SEARCH records
 IF found DISPLAY student
 ELSE DISPLAY not found
END
```

## UPDATE STUDENT
```
BEGIN
 INPUT roll number
 SEARCH student
 IF not found DISPLAY error
 ELSE
   INPUT field and new value
   VALIDATE field and value
   UPDATE record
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
 ELSE DISPLAY not found
END
```

## CALCULATE AVERAGE
```
BEGIN
 READ marks
 IF count is zero RETURN 0
 ELSE RETURN SUM(marks) / count
END
```

## CALCULATE GRADE
```
BEGIN
 INPUT average
 IF average >= 90 RETURN A+
 ELSE IF average >= 80 RETURN A
 ELSE IF average >= 70 RETURN B
 ELSE IF average >= 60 RETURN C
 ELSE IF average >= 50 RETURN D
 ELSE RETURN F
END
```

## SAVE AND LOAD
```
SAVE: Convert records to list, write temporary JSON file, replace data file.
LOAD: If file missing create empty file; otherwise parse JSON and build dictionary by roll number.
```
