# Flowchart Collection

Flowcharts use Mermaid syntax and render on GitHub.

## Student Registration
```mermaid
flowchart TD
 A([Start]) --> B[/Enter student details/]
 B --> C{Roll number valid and unique?}
 C -- No --> D[Display error]
 D --> B
 C -- Yes --> E[/Enter subjects, marks and attendance/]
 E --> F{Marks and attendance from 0 to 100?}
 F -- No --> G[Display validation error]
 G --> E
 F -- Yes --> H[Add student record]
 H --> I[Save records]
 I --> J([Stop])
```

## Student Search
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Record exists?}
 C -- Yes --> D[Display student record]
 C -- No --> E[Display record not found]
 D --> F([Stop])
 E --> F
```

## Update Record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Student found?}
 C -- No --> D[Display record not found]
 C -- Yes --> E[/Enter field and new value/]
 E --> F{Field and value valid?}
 F -- No --> G[Display error]
 G --> E
 F -- Yes --> H[Update student record]
 H --> I[Save records]
 I --> J([Stop])
 D --> J
```

## Delete Record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Student found?}
 C -- Yes --> D[Delete student record]
 D --> E[Save records]
 C -- No --> F[Display record not found]
 E --> G([Stop])
 F --> G
```

## Save Data
```mermaid
flowchart TD
 A([Start]) --> B[Get current student records]
 B --> C[Convert records to list]
 C --> D[Write records to temporary JSON file]
 D --> E{Write successful?}
 E -- No --> F[Handle file error]
 E -- Yes --> G[Replace data file with temporary file]
 G --> H([Stop])
 F --> H
```

## Load Data
```mermaid
flowchart TD
 A([Start]) --> B{Student data file exists?}
 B -- No --> C[Create empty JSON data file]
 B -- Yes --> D[Read JSON data]
 C --> H[Return empty student records]
 D --> E{JSON structure valid?}
 E -- No --> F[Raise data error]
 E -- Yes --> G[Build records using roll numbers]
 G --> I[Return student records]
 H --> I
 F --> J([Stop])
 I --> J
```

## Generate Report Card
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Student found?}
 C -- No --> D[Display record not found]
 C -- Yes --> E[Calculate average marks]
 E --> F[Generate grade]
 F --> G[Calculate average attendance]
 G --> H[Prepare report card]
 H --> I[Save report card file]
 I --> J([Stop])
 D --> J
```
