# Exception Handling Report

| Situation | Handling |
|---|---|
| Marks or attendance outside 0–100 | ValueError |
| Duplicate roll number | ValueError |
| Empty roll number or name | ValueError |
| Missing student during update | KeyError |
| Invalid average for grade | ValueError |
| Missing data file | Create empty JSON file |
| Invalid JSON | ValueError |
| Invalid menu option | Display error and continue |
| File read/write error | OSError handled in main menu |

The menu catches common errors inside its loop so the program can continue after an invalid operation.
