from flask import Flask, render_template, request, redirect
import database

app = Flask(__name__)

# Initialize database
database.create_table()

@app.route("/")
def home():
    employees = database.get_employees()
    return render_template(
        "index.html",
        employees=employees
    )

@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    role = request.form.get("role", "").strip()

    if not name or not role:
        return "Name and role are required", 400

    database.add_employee(name, role)

    return redirect("/")

@app.route("/delete/<int:employee_id>", methods=["POST"])
def delete(employee_id):
    database.delete_employee(employee_id)
    return redirect("/")

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
