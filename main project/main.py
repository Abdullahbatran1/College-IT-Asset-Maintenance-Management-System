"""
College IT Asset & Maintenance Management System
Python 3 + Tkinter + SQLite
Run: python main.py
"""
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from backend import Backend

class AssetApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("College IT Assets & Maintenance")
        self.geometry("1180x740")
        self.minsize(980, 620)
        self.api = Backend()
        self.selected = {}
        self.configure(bg="#f3f5f8")
        self.style = ttk.Style(self)
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass
        self.style.configure("Treeview", rowheight=27, font=("Segoe UI", 9))
        self.style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        self.style.configure("TButton", padding=6)
        self.build_header()
        self.build_tabs()
        self.refresh_all()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def build_header(self):
        header = tk.Frame(self, bg="#17324d", height=82)
        header.pack(fill="x")
        tk.Label(header, text="COLLEGE IT ASSET MANAGEMENT", bg="#17324d",
                 fg="white", font=("Segoe UI", 17, "bold")).pack(anchor="w", padx=22, pady=(14, 0))
        tk.Label(header, text="Track devices, locations, faults, maintenance and service history",
                 bg="#17324d", fg="#d6e2ef", font=("Segoe UI", 9)).pack(anchor="w", padx=23, pady=(2, 12))

    def build_tabs(self):
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=14, pady=14)
        self.dashboard = ttk.Frame(self.tabs, padding=12)
        self.devices_tab = ttk.Frame(self.tabs, padding=10)
        self.departments_tab = ttk.Frame(self.tabs, padding=10)
        self.employees_tab = ttk.Frame(self.tabs, padding=10)
        self.maintenance_tab = ttk.Frame(self.tabs, padding=10)
        self.faults_tab = ttk.Frame(self.tabs, padding=10)
        self.mods_tab = ttk.Frame(self.tabs, padding=10)
        self.reports_tab = ttk.Frame(self.tabs, padding=10)
        for tab, title in [
            (self.dashboard, "Dashboard"), (self.devices_tab, "Devices"),
            (self.departments_tab, "Departments"), (self.employees_tab, "Employees"),
            (self.maintenance_tab, "Maintenance"), (self.faults_tab, "Faults"),
            (self.mods_tab, "Modifications"), (self.reports_tab, "Reports")
        ]:
            self.tabs.add(tab, text=title)
        self.build_dashboard()
        self.build_devices()
        self.build_departments()
        self.build_employees()
        self.build_history_tab(self.maintenance_tab, "maintenance")
        self.build_history_tab(self.faults_tab, "faults")
        self.build_history_tab(self.mods_tab, "modifications")
        self.build_reports()

    def labeled_entry(self, parent, label, row, col, width=22):
        ttk.Label(parent, text=label).grid(row=row, column=col, sticky="w", padx=5, pady=4)
        entry = ttk.Entry(parent, width=width)
        entry.grid(row=row, column=col+1, sticky="ew", padx=5, pady=4)
        return entry

    def tree(self, parent, columns, headings=None, height=11):
        wrap = ttk.Frame(parent)
        wrap.pack(fill="both", expand=True, pady=(8, 0))
        tv = ttk.Treeview(wrap, columns=columns, show="headings", height=height)
        for c in columns:
            tv.heading(c, text=(headings or {}).get(c, c.replace("_", " ").title()))
            tv.column(c, width=125, anchor="center")
        sy = ttk.Scrollbar(wrap, orient="vertical", command=tv.yview)
        sx = ttk.Scrollbar(wrap, orient="horizontal", command=tv.xview)
        tv.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        tv.grid(row=0, column=0, sticky="nsew")
        sy.grid(row=0, column=1, sticky="ns")
        sx.grid(row=1, column=0, sticky="ew")
        wrap.rowconfigure(0, weight=1); wrap.columnconfigure(0, weight=1)
        return tv

    def action_buttons(self, parent, refresh, clear, delete=None):
        bar = ttk.Frame(parent)
        bar.pack(fill="x", pady=6)
        ttk.Button(bar, text="Save / Add", command=refresh).pack(side="left", padx=3)
        ttk.Button(bar, text="Clear Form", command=clear).pack(side="left", padx=3)
        if delete:
            ttk.Button(bar, text="Delete Selected", command=delete).pack(side="left", padx=3)
        ttk.Button(bar, text="Refresh", command=self.refresh_all).pack(side="right", padx=3)

    def build_dashboard(self):
        ttk.Label(self.dashboard, text="Overview", font=("Segoe UI", 16, "bold")).pack(anchor="w", pady=(2, 10))
        self.stat_frame = ttk.Frame(self.dashboard)
        self.stat_frame.pack(fill="x")
        self.stat_labels = {}
        for key, label in [("devices","Total devices"),("working","Working"),("repair","Under repair"),("retired","Retired")]:
            box = ttk.LabelFrame(self.stat_frame, text=label, padding=16)
            box.pack(side="left", fill="x", expand=True, padx=5)
            val = ttk.Label(box, text="0", font=("Segoe UI", 22, "bold"))
            val.pack()
            self.stat_labels[key] = val
        ttk.Label(self.dashboard, text="Recent maintenance", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(22, 4))
        self.dash_tree = self.tree(self.dashboard, ("date","asset_code","device","description","employee"), height=10)

    def build_devices(self):
        form = ttk.LabelFrame(self.devices_tab, text="Device information", padding=8)
        form.pack(fill="x")
        self.device_fields = {}
        specs = [
            ("asset_code","Asset code",0,0),("device_name","Device name",0,2),
            ("category","Category",1,0),("brand","Brand",1,2),
            ("model","Model",2,0),("serial_number","Serial number",2,2),
            ("received_date","Received date (YYYY-MM-DD)",3,0),
            ("specifications","Technical specifications",3,2),
        ]
        for key, label, r, c in specs:
            self.device_fields[key] = self.labeled_entry(form, label, r, c, 28)
        ttk.Label(form, text="Department").grid(row=4,column=0,sticky="w",padx=5,pady=4)
        self.device_department = ttk.Combobox(form, state="readonly", width=25)
        self.device_department.grid(row=4,column=1,sticky="ew",padx=5,pady=4)
        ttk.Label(form, text="Status").grid(row=4,column=2,sticky="w",padx=5,pady=4)
        self.device_status = ttk.Combobox(form, state="readonly", values=["Working","Under repair","Out of service","Retired"], width=25)
        self.device_status.set("Working")
        self.device_status.grid(row=4,column=3,sticky="ew",padx=5,pady=4)
        ttk.Label(form, text="Notes").grid(row=5,column=0,sticky="w",padx=5,pady=4)
        self.device_notes = ttk.Entry(form, width=70)
        self.device_notes.grid(row=5,column=1,columnspan=3,sticky="ew",padx=5,pady=4)
        for c in (1,3): form.columnconfigure(c, weight=1)
        self.device_search = ttk.Entry(self.devices_tab)
        self.device_search.pack(side="left", pady=(10,0))
        ttk.Button(self.devices_tab, text="Search code/name", command=self.search_devices).pack(side="left", padx=5, pady=(10,0))
        # Keep action buttons above the expanding table so they remain visible.
        self.action_buttons(self.devices_tab, self.save_device, self.clear_device, self.delete_device)
        self.device_tree = self.tree(self.devices_tab, ("id","asset_code","device_name","category","department","status","received_date"))
        self.device_tree.bind("<<TreeviewSelect>>", self.select_device)

    def build_departments(self):
        form = ttk.LabelFrame(self.departments_tab, text="Department / Lab", padding=8); form.pack(fill="x")
        self.dep_name = self.labeled_entry(form,"Name",0,0)
        self.dep_location = self.labeled_entry(form,"Location",0,2)
        self.dep_notes = self.labeled_entry(form,"Notes",1,0,50)
        self.action_buttons(self.departments_tab,self.save_department,self.clear_department,self.delete_department)
        self.dep_tree = self.tree(self.departments_tab,("id","name","location","notes"))
        self.dep_tree.bind("<<TreeviewSelect>>", self.select_department)

    def build_employees(self):
        form = ttk.LabelFrame(self.employees_tab,text="Employee information",padding=8); form.pack(fill="x")
        self.emp_name = self.labeled_entry(form,"Full name",0,0)
        self.emp_job = self.labeled_entry(form,"Job title",0,2)
        self.emp_phone = self.labeled_entry(form,"Phone",1,0)
        ttk.Label(form,text="Department").grid(row=1,column=2,sticky="w",padx=5,pady=4)
        self.emp_department = ttk.Combobox(form,state="readonly",width=22); self.emp_department.grid(row=1,column=3,padx=5,pady=4,sticky="ew")
        self.action_buttons(self.employees_tab,self.save_employee,self.clear_employee,self.delete_employee)
        self.emp_tree = self.tree(self.employees_tab,("id","name","job","phone","department"))
        self.emp_tree.bind("<<TreeviewSelect>>",self.select_employee)

    def build_history_tab(self, parent, kind):
        title = {"maintenance":"Maintenance record","faults":"Fault record","modifications":"Modification record"}[kind]
        form = ttk.LabelFrame(parent,text=title,padding=8); form.pack(fill="x")
        setattr(self,kind+"_device",ttk.Combobox(form,state="readonly",width=27))
        ttk.Label(form,text="Device (asset code)").grid(row=0,column=0,sticky="w",padx=5,pady=4)
        getattr(self,kind+"_device").grid(row=0,column=1,sticky="ew",padx=5,pady=4)
        setattr(self,kind+"_date",self.labeled_entry(form,"Date (YYYY-MM-DD)",0,2))
        setattr(self,kind+"_desc",self.labeled_entry(form,"Description",1,0,55))
        setattr(self,kind+"_employee",ttk.Combobox(form,state="readonly",width=27))
        ttk.Label(form,text="Responsible employee").grid(row=1,column=2,sticky="w",padx=5,pady=4)
        getattr(self,kind+"_employee").grid(row=1,column=3,sticky="ew",padx=5,pady=4)
        if kind=="maintenance":
            self.maintenance_type=self.labeled_entry(form,"Type",2,0)
            self.maintenance_cost=self.labeled_entry(form,"Cost",2,2)
            cols=("id","date","asset_code","description","type","cost","employee")
        elif kind=="faults":
            self.fault_severity=ttk.Combobox(form,state="readonly",values=["Low","Medium","High","Critical"],width=20)
            self.fault_severity.set("Medium")
            ttk.Label(form,text="Severity").grid(row=2,column=0,sticky="w",padx=5,pady=4)
            self.fault_severity.grid(row=2,column=1,sticky="ew",padx=5,pady=4)
            self.fault_resolution=self.labeled_entry(form,"Resolution",2,2)
            cols=("id","date","asset_code","description","severity","resolution","employee")
        else:
            cols=("id","date","asset_code","description","employee")
        for c in (1,3): form.columnconfigure(c,weight=1)
        self.action_buttons(parent,lambda k=kind:self.save_history(k),lambda k=kind:self.clear_history(k),
                            lambda k=kind:self.delete_history(k))
        tv=self.tree(parent,cols)
        setattr(self,kind+"_tree",tv)
        tv.bind("<<TreeviewSelect>>",lambda e,k=kind:self.select_history(k))

    def build_reports(self):
        ttk.Label(self.reports_tab,text="Reports & search",font=("Segoe UI",15,"bold")).pack(anchor="w")
        row=ttk.Frame(self.reports_tab); row.pack(fill="x",pady=8)
        ttk.Label(row,text="Search asset code or device name").pack(side="left")
        self.report_search=ttk.Entry(row,width=35); self.report_search.pack(side="left",padx=6)
        ttk.Button(row,text="Search",command=self.search_devices).pack(side="left")
        ttk.Button(row,text="Show all devices",command=self.refresh_all).pack(side="left",padx=5)
        ttk.Button(row,text="Export device report (CSV)",command=self.export_csv).pack(side="right")
        self.report_tree=self.tree(self.reports_tab,("asset_code","device","category","department","status","last_maintenance"),height=16)
        self.report_summary=ttk.Label(self.reports_tab,text="",font=("Segoe UI",10,"bold"))
        self.report_summary.pack(anchor="w",pady=8)

    def refresh_all(self):
        self.refresh_departments(); self.refresh_employees(); self.refresh_devices()
        self.refresh_history("maintenance"); self.refresh_history("faults"); self.refresh_history("modifications")
        self.refresh_dashboard(); self.refresh_reports()

    def refresh_departments(self):
        rows=self.api.departments()
        self.fill_tree(self.dep_tree,rows)
        vals=[f"{r[0]} - {r[1]}" for r in rows]
        self.device_department["values"]=vals; self.emp_department["values"]=vals

    def refresh_employees(self):
        rows=self.api.employees()
        self.fill_tree(self.emp_tree,rows)
        vals=[f"{r[0]} - {r[1]}" for r in rows]
        for k in ("maintenance","faults","modifications"):
            getattr(self,k+"_employee")["values"]=vals

    def refresh_devices(self):
        rows=self.api.devices()
        self.fill_tree(self.device_tree,rows)
        vals=[f"{r[0]} - {r[1]} | {r[2]}" for r in rows]
        for k in ("maintenance","faults","modifications"):
            getattr(self,k+"_device")["values"]=vals

    def refresh_history(self,kind):
        self.fill_tree(getattr(self,kind+"_tree"),self.api.history(kind))

    def fill_tree(self,tv,rows):
        tv.delete(*tv.get_children())
        for row in rows: tv.insert("","end",values=row)

    def refresh_dashboard(self):
        counts={
            "devices":self.api.count_devices(),
            "working":self.api.count_devices("Working"),
            "repair":self.api.count_devices("Under repair"),
            "retired":self.api.count_devices("Retired")
        }
        for k,v in counts.items(): self.stat_labels[k].config(text=str(v))
        self.fill_tree(self.dash_tree,self.api.recent_maintenance())

    def refresh_reports(self):
        rows=self.api.report()
        self.fill_tree(self.report_tree,rows)
        self.report_summary.config(text=f"Devices: {len(rows)} | Working: {sum(1 for r in rows if r[4]=='Working')} | Under repair: {sum(1 for r in rows if r[4]=='Under repair')} | Out of service: {sum(1 for r in rows if r[4]=='Out of service')} | Retired: {sum(1 for r in rows if r[4]=='Retired')}")

    def selected_id(self,tv):
        sel=tv.selection()
        if not sel: return None
        return tv.item(sel[0],"values")[0]

    def get_combo_id(self,combo):
        value=combo.get()
        return int(value.split(" - ",1)[0]) if value else None

    def clear_entries(self,fields):
        for f in fields: f.delete(0,"end")

    def save_device(self):
        f=self.device_fields
        vals=[f[k].get().strip() for k in ("asset_code","device_name","category","brand","model","serial_number","specifications","received_date")]
        if not vals[0] or not vals[1]:
            messagebox.showwarning("Missing data","Asset code and device name are required."); return
        try:
            dep=self.get_combo_id(self.device_department)
            status=self.device_status.get() or "Working"
            keys=("asset_code","device_name","category","brand","model","serial_number","specifications","received_date")
            data=dict(zip(keys,vals), department_id=dep, current_status=status, notes=self.device_notes.get().strip())
            self.api.save("devices",data,self.selected.get("device"))
            self.clear_device(); self.refresh_all()
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate asset code","Asset code must be unique.")
        except ValueError:
            messagebox.showerror("Invalid data","Please check the entered values.")

    def select_device(self,event=None):
        rid=self.selected_id(self.device_tree)
        if not rid:return
        v=self.api.get("devices",rid,"asset_code,device_name,category,brand,model,serial_number,specifications,received_date,department_id,current_status,notes")
        if not v:return
        self.selected["device"]=int(rid)
        for key,val in zip(("asset_code","device_name","category","brand","model","serial_number","specifications","received_date"),v[:8]):
            self.device_fields[key].delete(0,"end"); self.device_fields[key].insert(0,val or "")
        self.device_department.set(next((x for x in self.device_department["values"] if x.startswith(f"{v[8]} - ")), ""))
        self.device_status.set(v[9]); self.device_notes.delete(0,"end"); self.device_notes.insert(0,v[10] or "")

    def clear_device(self):
        self.clear_entries(list(self.device_fields.values())+[self.device_notes])
        self.device_department.set(""); self.device_status.set("Working"); self.selected.pop("device",None)
        self.device_tree.selection_remove(self.device_tree.selection())

    def delete_device(self):
        rid=self.selected_id(self.device_tree)
        if not rid:return messagebox.showinfo("Select device","Select a device first.")
        if messagebox.askyesno("Confirm","Delete this device and its linked history?"):
            self.api.delete("devices",rid); self.clear_device(); self.refresh_all()

    def search_devices(self):
        term=(self.device_search.get() if hasattr(self,"device_search") else self.report_search.get()).strip()
        rows=self.api.search_devices(term)
        self.fill_tree(self.device_tree,rows); self.tabs.select(self.devices_tab)

    def save_department(self):
        name=self.dep_name.get().strip()
        if not name:return messagebox.showwarning("Missing data","Department name is required.")
        try:
            rid=self.selected.get("department")
            self.api.save("departments",{"name":name,"location":self.dep_location.get(),"notes":self.dep_notes.get()},rid)
            self.clear_department();self.refresh_all()
        except sqlite3.IntegrityError:messagebox.showerror("Duplicate","This department already exists.")
    def select_department(self,event=None):
        rid=self.selected_id(self.dep_tree)
        if rid:
            self.selected["department"]=int(rid)
            r=self.api.get("departments",rid,"name,location,notes")
            for w,v in zip((self.dep_name,self.dep_location,self.dep_notes),r):w.delete(0,"end");w.insert(0,v or "")
    def clear_department(self):
        self.clear_entries([self.dep_name,self.dep_location,self.dep_notes]);self.selected.pop("department",None)
    def delete_department(self):
        rid=self.selected_id(self.dep_tree)
        if rid and messagebox.askyesno("Confirm","Delete selected department? Devices/employees will remain without a department."):
            self.api.delete("departments",rid);self.clear_department();self.refresh_all()

    def save_employee(self):
        name=self.emp_name.get().strip()
        if not name:return messagebox.showwarning("Missing data","Employee name is required.")
        dep=self.get_combo_id(self.emp_department)
        rid=self.selected.get("employee")
        self.api.save("employees",{"full_name":name,"job_title":self.emp_job.get(),"phone":self.emp_phone.get(),"department_id":dep},rid)
        self.clear_employee();self.refresh_all()
    def select_employee(self,event=None):
        rid=self.selected_id(self.emp_tree)
        if rid:
            self.selected["employee"]=int(rid);r=self.api.get("employees",rid,"full_name,job_title,phone,department_id")
            for w,v in zip((self.emp_name,self.emp_job,self.emp_phone),r[:3]):w.delete(0,"end");w.insert(0,v or "")
            self.emp_department.set(next((x for x in self.emp_department["values"] if x.startswith(f"{r[3]} - ")),""))
    def clear_employee(self):
        self.clear_entries([self.emp_name,self.emp_job,self.emp_phone]);self.emp_department.set("");self.selected.pop("employee",None)
    def delete_employee(self):
        rid=self.selected_id(self.emp_tree)
        if rid and messagebox.askyesno("Confirm","Delete selected employee? Existing history will keep its record with no employee link."):
            self.api.delete("employees",rid);self.clear_employee();self.refresh_all()

    def save_history(self,kind):
        device=self.get_combo_id(getattr(self,kind+"_device"))
        dt=getattr(self,kind+"_date").get().strip()
        desc=getattr(self,kind+"_desc").get().strip()
        emp=self.get_combo_id(getattr(self,kind+"_employee"))
        if not device or not dt or not desc:
            return messagebox.showwarning("Missing data","Device, date and description are required.")
        try: date.fromisoformat(dt)
        except ValueError:return messagebox.showerror("Invalid date","Use YYYY-MM-DD, for example 2026-12-21.")
        if kind=="maintenance":
            typ=self.maintenance_type.get().strip()
            try:cost=float(self.maintenance_cost.get() or 0)
            except ValueError:return messagebox.showerror("Invalid cost","Cost must be numeric.")
            extra={"maintenance_type":typ,"cost":cost}
        elif kind=="faults":
            extra={"severity":self.fault_severity.get() or "Medium","resolution":self.fault_resolution.get().strip()}
        else:
            extra={}
        date_col={"maintenance":"maintenance_date","faults":"fault_date","modifications":"modification_date"}[kind]
        data={"device_id":device,date_col:dt,"description":desc,"employee_id":emp,**extra}
        self.api.save(kind,data,self.selected.get(kind))
        self.clear_history(kind);self.refresh_all()
    def select_history(self,kind):
        rid=self.selected_id(getattr(self,kind+"_tree"))
        if not rid:return
        self.selected[kind]=int(rid)
        if kind=="maintenance":
            r=self.api.get("maintenance",rid,"device_id,maintenance_date,description,employee_id,maintenance_type,cost")
            self.maintenance_type.delete(0,"end");self.maintenance_type.insert(0,r[4] or "")
            self.maintenance_cost.delete(0,"end");self.maintenance_cost.insert(0,str(r[5] or 0))
        elif kind=="faults":
            r=self.api.get("faults",rid,"device_id,fault_date,description,employee_id,severity,resolution")
            self.fault_severity.set(r[4]);self.fault_resolution.delete(0,"end");self.fault_resolution.insert(0,r[5] or "")
        else:r=self.api.get("modifications",rid,"device_id,modification_date,description,employee_id")
        getattr(self,kind+"_device").set(next((x for x in getattr(self,kind+"_device")["values"] if x.startswith(f"{r[0]} - ")),""))
        getattr(self,kind+"_date").delete(0,"end");getattr(self,kind+"_date").insert(0,r[1])
        getattr(self,kind+"_desc").delete(0,"end");getattr(self,kind+"_desc").insert(0,r[2])
        getattr(self,kind+"_employee").set(next((x for x in getattr(self,kind+"_employee")["values"] if x.startswith(f"{r[3]} - ")),""))
    def clear_history(self,kind):
        getattr(self,kind+"_device").set("")
        self.clear_entries([getattr(self,kind+"_date"),getattr(self,kind+"_desc")])
        getattr(self,kind+"_employee").set("");self.selected.pop(kind,None)
        if kind=="maintenance":
            self.clear_entries([self.maintenance_type,self.maintenance_cost])
        elif kind=="faults":
            self.fault_severity.set("Medium");self.fault_resolution.delete(0,"end")
    def delete_history(self,kind):
        rid=self.selected_id(getattr(self,kind+"_tree"))
        if not rid:return messagebox.showinfo("Select record","Select a record first.")
        if messagebox.askyesno("Confirm","Delete selected record?"):
            self.api.delete(kind,rid);self.clear_history(kind);self.refresh_all()

    def export_csv(self):
        import csv
        from tkinter import filedialog
        path=filedialog.asksaveasfilename(defaultextension=".csv",filetypes=[("CSV files","*.csv")],initialfile="device_report.csv")
        if not path:return
        rows=self.api.export_rows()
        with open(path,"w",newline="",encoding="utf-8-sig") as f:
            w=csv.writer(f);w.writerow(["Asset code","Device","Category","Brand","Model","Department","Status","Received date","Last maintenance"]);w.writerows(rows)
        messagebox.showinfo("Export complete",f"Report saved to:\n{path}")

    def on_close(self):
        self.api.close();self.destroy()

if __name__ == "__main__":
    app=AssetApp()
    app.mainloop()
