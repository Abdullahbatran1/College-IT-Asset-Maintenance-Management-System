# Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    DEPARTMENTS ||--o{ DEVICES : contains
    DEPARTMENTS ||--o{ EMPLOYEES : assigns
    DEVICES ||--o{ MAINTENANCE : has
    DEVICES ||--o{ FAULTS : experiences
    DEVICES ||--o{ MODIFICATIONS : receives
    EMPLOYEES ||--o{ MAINTENANCE : performs
    EMPLOYEES ||--o{ FAULTS : handles
    EMPLOYEES ||--o{ MODIFICATIONS : performs

    DEPARTMENTS {
      int department_id PK
      string name
      string location
      string notes
    }
    EMPLOYEES {
      int employee_id PK
      string full_name
      string job_title
      string phone
      int department_id FK
    }
    DEVICES {
      int device_id PK
      string asset_code UK
      string device_name
      string category
      string brand
      string model
      string serial_number
      string specifications
      date received_date
      int department_id FK
      string current_status
      string notes
    }
    MAINTENANCE {
      int maintenance_id PK
      int device_id FK
      date maintenance_date
      string maintenance_type
      string description
      real cost
      int employee_id FK
    }
    FAULTS {
      int fault_id PK
      int device_id FK
      date fault_date
      string description
      string severity
      string resolution
      int employee_id FK
    }
    MODIFICATIONS {
      int modification_id PK
      int device_id FK
      date modification_date
      string description
      int employee_id FK
    }
```

`asset_code` is unique and is the human-readable identifier printed/assigned to each asset. `device_id` is the internal primary key. Each device may have many maintenance, fault, and modification records.
