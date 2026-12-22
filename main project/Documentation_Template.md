# Project Documentation
## College IT Asset & Maintenance Management System

### 1. Cover Page
- **Project title:** College IT Asset & Maintenance Management System
- **Course:** Introduction to Information Systems
- **Academic year:** [Fill in]
- **Semester:** [Fill in]
- **Teaching assistant:** Eng. Taha Talaat
- **Team members:** [Add the six names, section numbers, and seat numbers/student codes if applicable]

### 2. Team Contributions
| Team member | Assigned component | What the member implemented |
|---|---|---|
| Member 1 | Database design | SQLite schema, primary keys, foreign keys, and relationships |
| Member 2 | Main interface | Tkinter window, navigation, dashboard layout |
| Member 3 | Device management | Add, edit, delete, search, and device status |
| Member 4 | Departments and employees | Manage college departments/labs and responsible employees |
| Member 5 | Maintenance and fault records | Add and manage maintenance and fault history |
| Member 6 | Modifications, reports, and documentation | Modification history, reports, testing, and documentation integration |

> Replace the generic member labels with the actual names and adjust contributions to match the work each person truly completed.

### 3. Project Overview
The College IT Asset & Maintenance Management System is a desktop application designed to help a college register and monitor its technological assets. Each device receives a unique asset code. The system stores its basic information, technical specifications, receiving date, assigned department or laboratory, current status, and complete maintenance-related history.

The system addresses the problem of losing track of college devices, overlooking maintenance, and lacking a centralized record of faults and modifications. Its objective is to make asset information easier to retrieve and to preserve a device history from its arrival at the college until retirement.

### 4. Core Features
1. Register a device using a unique asset code.
2. Edit, delete, and search device records.
3. Assign devices to departments or laboratories.
4. Register employees responsible for technical work.
5. Record maintenance operations, dates, descriptions, costs, and responsible employees.
6. Record faults, severity, resolutions, and responsible employees.
7. Record device modifications and their dates.
8. Track the current status of each device.
9. Display dashboard statistics and recent maintenance.
10. Display a device report and export it as CSV.

### 5. Technologies and Libraries
- Python 3: application programming language.
- Tkinter and ttk: graphical user interface.
- SQLite: relational database.
- `sqlite3`: database connectivity.
- `csv`: exporting device reports.
- `datetime`: validating dates.

### 6. Database Design
The database contains six related tables:
- **Departments:** college departments and laboratories.
- **Employees:** staff members responsible for assets or technical operations.
- **Devices:** device identity, specifications, location, received date, and status.
- **Maintenance:** maintenance history for devices.
- **Faults:** fault history, severity, and resolution.
- **Modifications:** changes made to devices.

Primary keys uniquely identify rows. Foreign keys connect devices to departments and connect history records to devices and employees. The ERD is provided in `ERD.md`.

### 7. Application Screenshots
Insert screenshots captured from the running application:
- Dashboard.
- Devices tab showing sample registered assets.
- Departments and Employees tabs.
- Maintenance and Faults tabs.
- Reports tab.

Add a short caption below each screenshot describing what it demonstrates.

### 8. Project Files
Add the team's GitHub or cloud-storage URL here: **[Insert project link]**

### 9. Testing
Test the following before the discussion:
- Add a department and an employee.
- Add a device with a unique asset code.
- Try adding another device with the same asset code and verify that the system rejects it.
- Edit and search for a device.
- Add maintenance, fault, and modification records.
- Confirm that records are linked to the correct device and employee.
- Change device status and verify dashboard/report counts.
- Export the device report to CSV.
- Close and reopen the application and confirm that records remain saved.

### 10. Limitations and Future Improvements
This academic prototype does not yet include login accounts, role-based access, automated backup, barcode/QR scanning, or deployment on a college network. These can be considered future improvements.
