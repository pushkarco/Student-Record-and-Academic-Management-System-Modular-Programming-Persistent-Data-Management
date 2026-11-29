# Flowchart Collection

Flowcharts use Mermaid syntax and render on GitHub.

## Registration
```mermaid
flowchart TD
 A([Start]) --> B[/Enter details/]
 B --> C{Unique roll number?}
 C -- No --> D[Show error]
 D --> B
 C -- Yes --> E[/Enter marks and attendance/]
 E --> F{Values from 0 to 100?}
 F -- No --> G[Show validation error]
 G --> E
 F -- Yes --> H[Add student]
 H --> I[Save JSON]
 I --> J([Stop])
```

## Search
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Record exists?}
 C -- Yes --> D[Display record]
 C -- No --> E[Display not found]
 D --> F([Stop])
 E --> F
```

## Update
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Found?}
 C -- No --> D[Display not found]
 C -- Yes --> E[/Enter field and value/]
 E --> F{Valid?}
 F -- No --> E
 F -- Yes --> G[Update record]
 G --> H[Save JSON]
 H --> I([Stop])
 D --> I
```

## Delete
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Found?}
 C -- Yes --> D[Delete record]
 D --> E[Save JSON]
 C -- No --> F[Display not found]
 E --> G([Stop])
 F --> G
```

## File Handling
```mermaid
flowchart TD
 A([Start]) --> B{File exists?}
 B -- No --> C[Create empty JSON]
 B -- Yes --> D[Read JSON]
 C --> E[Return records]
 D --> F{Valid data?}
 F -- No --> G[Raise data error]
 F -- Yes --> E
 E --> H([Stop])
 G --> H
```

## Report Card
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Student found?}
 C -- No --> D[Show not found]
 C -- Yes --> E[Calculate average and grade]
 E --> F[Calculate attendance]
 F --> G[Prepare report]
 G --> H[Save report file]
 H --> I([Stop])
 D --> I
```
