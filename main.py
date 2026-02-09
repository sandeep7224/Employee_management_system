import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

# ================= DATABASE CONNECTION =================
def connect_db():
    """Create database and employees table if not exists"""
    conn = sqlite3.connect("employees.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id TEXT UNIQUE,
            name TEXT,
            email TEXT,
            position TEXT,
            salary REAL,
            doj TEXT
        )
    """)
    conn.commit()
    return conn


# ================= GENERATE EMPLOYEE ID =================
def generate_employee_id():
    """Generate next employee ID based on highest existing ID"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT emp_id FROM employees ORDER BY id DESC LIMIT 1")
    last = cursor.fetchone()
    conn.close()

    if last is None:
        return "EMP001"

    num = int(last[0].replace("EMP", ""))
    return f"EMP{num+1:03d}"


# ================= ADD EMPLOYEE =================
def add_employee_to_db():
    """Validate and insert new employee into database"""
    name = entry_name.get().strip()
    email = entry_email.get().strip().lower()
    position = entry_position.get().strip()
    salary = entry_salary.get().strip()
    doj = entry_doj.get().strip()

    if not all([name, email, position, salary, doj]):
        messagebox.showerror("Error", "All fields are required!")
        return

    if not email.endswith("@gmail.com"):
        messagebox.showerror("Invalid Email", "Email must end with @gmail.com")
        return

    try:
        datetime.strptime(doj, "%Y-%m-%d")
        salary = float(salary)
    except:
        messagebox.showerror("Error", "Invalid date or salary format")
        return

    emp_id = generate_employee_id()

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO employees (emp_id, name, email, position, salary, doj)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (emp_id, name, email, position, salary, doj))
    conn.commit()
    conn.close()

    messagebox.showinfo("Success", f"Employee Added!\nID: {emp_id}")
    add_window.destroy()


# ================= ADD EMPLOYEE WINDOW =================
def open_add_employee_window():
    """Window for adding a new employee"""
    global add_window, entry_name, entry_email, entry_position, entry_salary, entry_doj

    add_window = tk.Toplevel(root)
    add_window.title("Add Employee")
    add_window.state('zoomed')  # Full screen

    form_frame = tk.Frame(add_window, bg="#f0f4f7")
    form_frame.pack(pady=50)

    label_font = ("Arial", 14)
    entry_font = ("Arial", 14)

    tk.Label(form_frame, text="Add New Employee", font=("Arial", 20, "bold"), bg="#f0f4f7").grid(row=0, columnspan=2, pady=20)

    tk.Label(form_frame, text="Name", font=label_font, bg="#f0f4f7").grid(row=1, column=0, pady=10, sticky="e")
    entry_name = tk.Entry(form_frame, font=entry_font, width=30)
    entry_name.grid(row=1, column=1)

    tk.Label(form_frame, text="Email", font=label_font, bg="#f0f4f7").grid(row=2, column=0, pady=10, sticky="e")
    entry_email = tk.Entry(form_frame, font=entry_font, width=30)
    entry_email.grid(row=2, column=1)

    tk.Label(form_frame, text="Position", font=label_font, bg="#f0f4f7").grid(row=3, column=0, pady=10, sticky="e")
    entry_position = tk.Entry(form_frame, font=entry_font, width=30)
    entry_position.grid(row=3, column=1)

    tk.Label(form_frame, text="Salary", font=label_font, bg="#f0f4f7").grid(row=4, column=0, pady=10, sticky="e")
    entry_salary = tk.Entry(form_frame, font=entry_font, width=30)
    entry_salary.grid(row=4, column=1)

    tk.Label(form_frame, text="Date of Joining (YYYY-MM-DD)", font=label_font, bg="#f0f4f7").grid(row=5, column=0, pady=10, sticky="e")
    entry_doj = tk.Entry(form_frame, font=entry_font, width=30)
    entry_doj.grid(row=5, column=1)

    tk.Button(form_frame, text="Submit", font=("Arial", 14, "bold"),
              bg="#28a745", fg="white", width=15, command=add_employee_to_db).grid(row=6, columnspan=2, pady=25)


# ================= DISPLAY EMPLOYEES =================
def display_employees():
    """Show all employees in a styled table"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT emp_id, name, email, position, salary, doj FROM employees")
    rows = cursor.fetchall()
    conn.close()

    win = tk.Toplevel(root)
    win.title("All Employees")
    win.state('zoomed')

    tk.Label(win, text="Employee Records", font=("Arial", 22, "bold"), bg="#e3f2fd").pack(fill="x")

    tree = ttk.Treeview(win, columns=("ID", "Name", "Email", "Position", "Salary", "DOJ"), show="headings")
    tree.pack(fill="both", expand=True, padx=20, pady=20)

    for col in ("ID", "Name", "Email", "Position", "Salary", "DOJ"):
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=150)

    for row in rows:
        tree.insert("", "end", values=row)

def promote_employee():
    """Window to search and select employee for promotion"""
    win = tk.Toplevel(root)
    win.title("Promote Employee")
    win.state('zoomed')
    win.configure(bg="#f0f4f7")

    tk.Label(win, text="Search Employee to Promote",
             font=("Arial", 20, "bold"), bg="#f0f4f7").pack(pady=20)

    search_var = tk.StringVar()

    search_entry = tk.Entry(win, textvariable=search_var,
                            font=("Arial", 14), width=30)
    search_entry.pack(pady=10)

    tree = ttk.Treeview(win, columns=("ID", "Name", "Position", "Salary"),
                        show="headings")
    tree.pack(fill="both", expand=True, padx=40, pady=20)

    for col in ("ID", "Name", "Position", "Salary"):
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=180)

    def load_data(text=""):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT emp_id, name, position, salary
            FROM employees
            WHERE name LIKE ?
        """, ('%' + text + '%',))
        rows = cursor.fetchall()
        conn.close()

        tree.delete(*tree.get_children())
        for row in rows:
            tree.insert("", "end", values=row)

    load_data()

    # Live search as user types
    search_var.trace("w", lambda *args: load_data(search_var.get()))

    # Double click to open update window
    def on_select(event):
        selected = tree.focus()
        if not selected:
            return
        emp_id = tree.item(selected)["values"][0]
        open_promote_window(emp_id)

    tree.bind("<Double-1>", on_select)

def open_promote_window(emp_id):
    """Window to update employee position and salary"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT name, position, salary FROM employees WHERE emp_id=?", (emp_id,))
    employee = cursor.fetchone()
    conn.close()

    win = tk.Toplevel(root)
    win.title("Update Employee")
    win.state('zoomed')
    win.configure(bg="#f0f4f7")

    form = tk.Frame(win, bg="#f0f4f7")
    form.pack(pady=60)

    label_font = ("Arial", 16)
    entry_font = ("Arial", 16)

    tk.Label(form, text="Promote Employee", font=("Arial", 24, "bold"),
             bg="#f0f4f7").grid(row=0, columnspan=2, pady=20)

    tk.Label(form, text=f"Employee ID: {emp_id}", font=label_font,
             bg="#f0f4f7").grid(row=1, columnspan=2, pady=10)

    tk.Label(form, text=f"Name: {employee[0]}", font=label_font,
             bg="#f0f4f7").grid(row=2, columnspan=2, pady=5)

    tk.Label(form, text=f"Current Position: {employee[1]}", font=label_font,
             bg="#f0f4f7").grid(row=3, columnspan=2, pady=5)

    tk.Label(form, text=f"Current Salary: {employee[2]}", font=label_font,
             bg="#f0f4f7").grid(row=4, columnspan=2, pady=5)

    tk.Label(form, text="New Position", font=label_font,
             bg="#f0f4f7").grid(row=5, column=0, pady=15, sticky="e")
    entry_position = tk.Entry(form, font=entry_font, width=25)
    entry_position.grid(row=5, column=1)

    tk.Label(form, text="New Salary", font=label_font,
             bg="#f0f4f7").grid(row=6, column=0, pady=15, sticky="e")
    entry_salary = tk.Entry(form, font=entry_font, width=25)
    entry_salary.grid(row=6, column=1)

    def update_employee():
        new_pos = entry_position.get().strip()
        new_sal = entry_salary.get().strip()

        if not new_pos and not new_sal:
            messagebox.showerror("Error", "Enter new position or salary")
            return

        conn = connect_db()
        cursor = conn.cursor()

        if new_pos:
            cursor.execute("UPDATE employees SET position=? WHERE emp_id=?", (new_pos, emp_id))

        if new_sal:
            try:
                cursor.execute("UPDATE employees SET salary=? WHERE emp_id=?", (float(new_sal), emp_id))
            except:
                messagebox.showerror("Error", "Salary must be a number")
                conn.close()
                return

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Employee promoted successfully!")
        win.destroy()

    tk.Button(form, text="Update Employee",
              font=("Arial", 16, "bold"),
              bg="#28a745", fg="white",
              command=update_employee).grid(row=7, columnspan=2, pady=30)



# ================= REMOVE EMPLOYEE =================
def remove_employee():
    """Search and delete employee (IDs remain unchanged)"""
    win = tk.Toplevel(root)
    win.title("Remove Employee")
    win.state('zoomed')

    tk.Label(win, text="Search Employee", font=("Arial", 18, "bold")).pack(pady=10)

    search_var = tk.StringVar()
    tk.Entry(win, textvariable=search_var, font=("Arial", 14), width=30).pack(pady=10)

    tree = ttk.Treeview(win, columns=("ID", "Name", "Position", "Salary"), show="headings")
    tree.pack(fill="both", expand=True, padx=20, pady=20)

    for col in ("ID", "Name", "Position", "Salary"):
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=150)

    def load_data(text=""):
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT emp_id, name, position, salary FROM employees WHERE name LIKE ?", ('%'+text+'%',))
        rows = cursor.fetchall()
        conn.close()

        tree.delete(*tree.get_children())
        for row in rows:
            tree.insert("", "end", values=row)

    search_var.trace("w", lambda *args: load_data(search_var.get()))
    load_data()

    def delete_selected():
        item = tree.focus()
        if not item:
            return
        emp_id = tree.item(item)["values"][0]

        if messagebox.askyesno("Confirm", f"Delete {emp_id}?"):
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM employees WHERE emp_id=?", (emp_id,))
            conn.commit()
            conn.close()
            load_data(search_var.get())

    tk.Button(win, text="Delete Selected", font=("Arial", 14, "bold"),
              bg="#dc3545", fg="white", command=delete_selected).pack(pady=15)


# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Employee Management System")
root.state('zoomed')  # Start full screen
root.configure(bg="#f0f4f7")

tk.Label(root, text="Employee Management System", font=("Arial", 28, "bold"),
         bg="#f0f4f7", fg="#333").pack(pady=40)

btn_style = {"font": ("Arial", 16, "bold"), "width": 25, "height": 2}

tk.Button(root, text="Add Employee", bg="#007bff", fg="white",
          command=open_add_employee_window, **btn_style).pack(pady=10)

tk.Button(root, text="Display Employees", bg="#17a2b8", fg="white",
          command=display_employees, **btn_style).pack(pady=10)

tk.Button(root, text="Promote Employee", bg="#ffc107", fg="black",
          command=promote_employee, **btn_style).pack(pady=10)


tk.Button(root, text="Remove Employee", bg="#dc3545", fg="white",
          command=remove_employee, **btn_style).pack(pady=10)

root.mainloop()
