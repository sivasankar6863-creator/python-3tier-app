import sqlite3

def get_connection():
    conn = sqlite3.connect("employees.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def get_employees():
    conn = get_connection()
    employees = conn.execute(
        "SELECT * FROM employees"
    ).fetchall()
    conn.close()
    return employees

def add_employee(name, role):
    conn = get_connection()
    conn.execute(
        "INSERT INTO employees (name, role) VALUES (?, ?)",
        (name, role)
    )
    conn.commit()
    conn.close()

def delete_employee(employee_id):
    conn = get_connection()
    conn.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )
    conn.commit()
    conn.close()
