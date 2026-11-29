# File Handling Implementation

Student records are stored in `Student_Data/students.json` using JSON format.

- **Create:** load_data creates the parent folder and an empty data file if missing.
- **Read:** load_data parses JSON and indexes records by roll number.
- **Write:** save_data converts the dictionary to a list and writes JSON.
- **Update/Delete:** the dictionary is modified, then save_data persists the result.
- **Reports:** save_report writes a text report in the Reports folder.

## Data Safety
save_data first writes to a temporary file. When writing succeeds, the temporary file replaces the main data file.

## Error Handling
Invalid JSON and unexpected data structures raise ValueError. Missing data files are created with an empty list.
