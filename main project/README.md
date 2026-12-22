# College IT Asset & Maintenance Management System

A desktop application for registering college technology assets and tracking their locations, faults, maintenance, modifications, responsible employees, and current status.

## Technology
- Python 3
- Tkinter (built into standard Python installations)
- SQLite (built into Python)
- CSV export (Python standard library)

## Run on Windows
1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. During installation, enable **Add Python to PATH**.
3. Extract this project ZIP.
4. Open the extracted folder.
5. Double-click `run.bat`, or open Command Prompt in this folder and run:
   ```bash
   python main.py
   ```
6. The database file `college_assets.db` is created automatically in the same folder on first run.

No third-party Python packages are required.

## Suggested first-use sequence
1. Add departments/labs.
2. Add employees.
3. Add devices and assign each one a unique asset code.
4. Add maintenance, fault, and modification records.
5. Review Dashboard and Reports.
6. Export the device report to CSV when needed.

## Main features
- Add, edit, search, and delete device records.
- Enforce a unique asset code for every device.
- Manage departments/labs and employees.
- Record maintenance dates, types, descriptions, costs, and responsible employees.
- Record faults, severity, resolution, and responsible employees.
- Record modifications and their dates.
- Track current device status.
- Dashboard statistics and recent maintenance.
- Device report with last maintenance date and CSV export.

## Database tables
- `departments`
- `employees`
- `devices`
- `maintenance`
- `faults`
- `modifications`

Foreign keys connect devices to departments, employees to departments, and all history records to their devices and responsible employees.

## Important notes
- Dates must use `YYYY-MM-DD`, for example `2026-12-21`.
- This is a working academic prototype. Before real institutional deployment, add user authentication, role-based permissions, automated backups, audit logging, stronger input validation, and an approved data-retention policy.
- The application is intended for demonstration with sample data. Do not enter sensitive personal or institutional data without permission.
# College-IT-Asset-Maintenance-Management-System
