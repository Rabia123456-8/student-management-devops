
import os
import time

from flask import (
    Flask,
    request,
    redirect,
    url_for,
    render_template_string,
)
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://student_user:student_pass@db:5432/student_db",
)

PAGE = '''
<!doctype html>
<html>
<head>
    <title>Student Management System</title>
</head>
<body>
    <h1>Student Management System</h1>
    <p>Manage student records using Flask and PostgreSQL.</p>

    <h2>Add Student</h2>
    <form method="post" action="/students">
        <input name="name" placeholder="Student name" required>
        <input name="email" type="email"
               placeholder="Email address" required>
        <button type="submit">Add Student</button>
    </form>

    {% if message %}
    <p id="success-message">{{ message }}</p>
    {% endif %}

    <h2>Students</h2>
    <table id="students-table" border="1">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Email</th>
        </tr>
        {% for s in students %}
        <tr>
            <td>{{ s.id }}</td>
            <td>{{ s.name }}</td>
            <td>{{ s.email }}</td>
        </tr>
        {% else %}
        <tr>
            <td colspan="3">No students found</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
'''


def connect():
    return psycopg2.connect(
        DATABASE_URL,
        connect_timeout=3,
    )


def initialize_database():
    for attempt in range(30):
        try:
            with connect() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "CREATE TABLE IF NOT EXISTS students ("
                        "id SERIAL PRIMARY KEY, "
                        "name VARCHAR(120) NOT NULL, "
                        "email VARCHAR(160) UNIQUE NOT NULL)"
                    )
            return
        except psycopg2.OperationalError:
            if attempt == 29:
                raise
            time.sleep(2)


@app.route("/health")
def health():
    try:
        with connect() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
        return {"status": "healthy"}, 200
    except psycopg2.Error:
        return {"status": "database unavailable"}, 503


@app.route("/")
def index():
    initialize_database()

    with connect() as conn:
        with conn.cursor(
            cursor_factory=RealDictCursor
        ) as cur:
            cur.execute(
                "SELECT id, name, email FROM students ORDER BY id"
            )
            students = cur.fetchall()

    return render_template_string(
        PAGE,
        students=students,
        message=request.args.get("message", ""),
    )


@app.route("/students", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not email:
        return "Name and email are required", 400

    initialize_database()

    try:
        with connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO students (name, email) "
                    "VALUES (%s, %s)",
                    (name, email),
                )
    except psycopg2.errors.UniqueViolation:
        return "A student with this email already exists", 409

    return redirect(
        url_for(
            "index",
            message="Student added successfully!",
        )
    )


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
