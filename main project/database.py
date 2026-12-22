"""طبقة قاعدة البيانات: إنشاء الجداول وتنفيذ الاستعلامات."""
import sqlite3

DB_NAME = "college_assets.db"

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    location TEXT,
    notes TEXT
);
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    job_title TEXT,
    phone TEXT,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
        ON UPDATE CASCADE ON DELETE SET NULL
);
CREATE TABLE IF NOT EXISTS devices (
    device_id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_code TEXT NOT NULL UNIQUE,
    device_name TEXT NOT NULL,
    category TEXT,
    brand TEXT,
    model TEXT,
    serial_number TEXT,
    specifications TEXT,
    received_date TEXT,
    department_id INTEGER,
    current_status TEXT NOT NULL DEFAULT 'Working',
    notes TEXT,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
        ON UPDATE CASCADE ON DELETE SET NULL
);
CREATE TABLE IF NOT EXISTS maintenance (
    maintenance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER NOT NULL,
    maintenance_date TEXT NOT NULL,
    maintenance_type TEXT,
    description TEXT NOT NULL,
    cost REAL DEFAULT 0,
    employee_id INTEGER,
    FOREIGN KEY (device_id) REFERENCES devices(device_id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
        ON UPDATE CASCADE ON DELETE SET NULL
);
CREATE TABLE IF NOT EXISTS faults (
    fault_id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER NOT NULL,
    fault_date TEXT NOT NULL,
    description TEXT NOT NULL,
    severity TEXT DEFAULT 'Medium',
    resolution TEXT,
    employee_id INTEGER,
    FOREIGN KEY (device_id) REFERENCES devices(device_id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
        ON UPDATE CASCADE ON DELETE SET NULL
);
CREATE TABLE IF NOT EXISTS modifications (
    modification_id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER NOT NULL,
    modification_date TEXT NOT NULL,
    description TEXT NOT NULL,
    employee_id INTEGER,
    FOREIGN KEY (device_id) REFERENCES devices(device_id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id)
        ON UPDATE CASCADE ON DELETE SET NULL
);
CREATE INDEX IF NOT EXISTS idx_devices_asset_code ON devices(asset_code);
CREATE INDEX IF NOT EXISTS idx_maintenance_device ON maintenance(device_id);
CREATE INDEX IF NOT EXISTS idx_faults_device ON faults(device_id);
"""

class Database:
    def __init__(self):
        self.conn = sqlite3.connect(DB_NAME)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript(SCHEMA)
        self.conn.commit()

    def all(self, query, params=()):
        return self.conn.execute(query, params).fetchall()

    def run(self, query, params=()):
        cur = self.conn.execute(query, params)
        self.conn.commit()
        return cur.lastrowid

    def close(self):
        self.conn.close()
