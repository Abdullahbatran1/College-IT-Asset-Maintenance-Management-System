"""الباك إند: كل العمليات على البيانات. الواجهة تنادي عليه ولا تكتب SQL."""
from database import Database

KEYS = {"departments": "department_id", "employees": "employee_id", "devices": "device_id",
        "maintenance": "maintenance_id", "faults": "fault_id", "modifications": "modification_id"}

HISTORY = {
    "maintenance": """SELECT m.maintenance_id,m.maintenance_date,v.asset_code,m.description,COALESCE(m.maintenance_type,''),m.cost,COALESCE(e.full_name,'')
                 FROM maintenance m JOIN devices v ON v.device_id=m.device_id LEFT JOIN employees e ON e.employee_id=m.employee_id ORDER BY m.maintenance_id DESC""",
    "faults": """SELECT f.fault_id,f.fault_date,v.asset_code,f.description,f.severity,COALESCE(f.resolution,''),COALESCE(e.full_name,'')
                 FROM faults f JOIN devices v ON v.device_id=f.device_id LEFT JOIN employees e ON e.employee_id=f.employee_id ORDER BY f.fault_id DESC""",
    "modifications": """SELECT m.modification_id,m.modification_date,v.asset_code,m.description,COALESCE(e.full_name,'')
                 FROM modifications m JOIN devices v ON v.device_id=m.device_id LEFT JOIN employees e ON e.employee_id=m.employee_id ORDER BY m.modification_id DESC""",
}


class Backend:
    def __init__(self):
        self.db = Database()

    # ---------- عرض ----------
    def departments(self):
        return self.db.all("SELECT department_id,name,COALESCE(location,''),COALESCE(notes,'') FROM departments ORDER BY name")

    def employees(self):
        return self.db.all("""SELECT e.employee_id,e.full_name,COALESCE(e.job_title,''),COALESCE(e.phone,''),COALESCE(d.name,'')
                            FROM employees e LEFT JOIN departments d ON d.department_id=e.department_id ORDER BY e.full_name""")

    def devices(self):
        return self.db.all("""SELECT v.device_id,v.asset_code,v.device_name,COALESCE(v.category,''),COALESCE(d.name,''),v.current_status,COALESCE(v.received_date,'')
                            FROM devices v LEFT JOIN departments d ON d.department_id=v.department_id ORDER BY v.device_id DESC""")

    def search_devices(self, term):
        return self.db.all("""SELECT v.device_id,v.asset_code,v.device_name,COALESCE(v.category,''),COALESCE(d.name,''),v.current_status,COALESCE(v.received_date,'')
                            FROM devices v LEFT JOIN departments d ON d.department_id=v.department_id
                            WHERE v.asset_code LIKE ? OR v.device_name LIKE ? ORDER BY v.device_id DESC""", (f"%{term}%", f"%{term}%"))

    def history(self, kind):
        return self.db.all(HISTORY[kind])

    def count_devices(self, status=None):
        if status is None:
            return self.db.all("SELECT COUNT(*) FROM devices")[0][0]
        return self.db.all("SELECT COUNT(*) FROM devices WHERE current_status=?", (status,))[0][0]

    def recent_maintenance(self):
        return self.db.all("""SELECT m.maintenance_date,v.asset_code,v.device_name,m.description,COALESCE(e.full_name,'')
                            FROM maintenance m JOIN devices v ON v.device_id=m.device_id
                            LEFT JOIN employees e ON e.employee_id=m.employee_id
                            ORDER BY m.maintenance_date DESC LIMIT 10""")

    def report(self):
        return self.db.all("""SELECT v.asset_code,v.device_name,COALESCE(v.category,''),COALESCE(d.name,''),v.current_status,
                         COALESCE((SELECT MAX(m.maintenance_date) FROM maintenance m WHERE m.device_id=v.device_id),'Not recorded')
                         FROM devices v LEFT JOIN departments d ON d.department_id=v.department_id ORDER BY v.asset_code""")

    def export_rows(self):
        return self.db.all("""SELECT v.asset_code,v.device_name,COALESCE(v.category,''),COALESCE(v.brand,''),COALESCE(v.model,''),
                         COALESCE(d.name,''),v.current_status,COALESCE(v.received_date,''),
                         COALESCE((SELECT MAX(m.maintenance_date) FROM maintenance m WHERE m.device_id=v.device_id),'')
                         FROM devices v LEFT JOIN departments d ON d.department_id=v.department_id ORDER BY v.asset_code""")

    # ---------- قراءة / حفظ / حذف ----------
    def get(self, table, record_id, columns):
        sql = f"SELECT {columns} FROM {table} WHERE {KEYS[table]}=?"
        rows = self.db.all(sql, (record_id,))
        return rows[0] if rows else None

    def save(self, table, data, record_id=None):
        """يضيف سجل جديد، أو يعدّل لو record_id موجود."""
        key = KEYS[table]
        if record_id:
            sets = ",".join(f"{c}=?" for c in data)
            return self.db.run(f"UPDATE {table} SET {sets} WHERE {key}=?", (*data.values(), record_id))
        marks = ",".join("?" * len(data))
        return self.db.run(f"INSERT INTO {table}({','.join(data)}) VALUES({marks})", tuple(data.values()))

    def delete(self, table, record_id):
        self.db.run(f"DELETE FROM {table} WHERE {KEYS[table]}=?", (record_id,))

    def close(self):
        self.db.close()
