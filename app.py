from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    return "API is running"


def init_db():  # database creation
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER
        )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------------- GET METHOD ----------------
@app.route("/students", methods=["GET"])
def get_student():

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()

    conn.close()

    print(rows)

    return jsonify(rows)


# ---------------- POST METHOD ----------------
@app.route("/students", methods=["POST"])
def add_student():

    data = request.json

    name = data["name"]
    age = data["age"]

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO student(name, age) VALUES(?, ?)",
        (name, age)
    )

    conn.commit()
    conn.close()

    print(data)

    return jsonify({
        "message": "student added successfully"
    }), 201


#----------------------put method-----------------

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):

    data = request.json

    name = data["name"]

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE student SET name=? WHERE id=?",
        (name, id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student updated"
    })


#-------------------delete--------------------
@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM student WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Student deleted"
    })

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)