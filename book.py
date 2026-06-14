from flask import Flask, request, jsonify
import sqlite3

app=Flask(__name__)

@app.route("/")
def home():
    return "api is running"


def init_db():
    conn = sqlite3.connect("book.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS book(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT)
    """)

    conn.commit()
    conn.close()

init_db() 


# GET
@app.route("/book",methods=["GET"])
def get_books():
    conn = sqlite3.connect("book.db")
    cursor = conn.cursor()

    cursor.execute("select * from book")

    rows=cursor.fetchall()
    conn.close()

    return jsonify(rows)


#POST

@app.route("/book",methods=["POST"])
def add_authors():
    data=request.json

    title=data["title"]
    author=data["author"]

    conn = sqlite3.connect("book.db")
    cursor = conn.cursor()

    cursor.execute(" INSERT INTO book(title,author) values(?,?)",
    (title,author)
    )
    conn.commit()
    conn.close()

    return jsonify({
        "Message":"books added sucessfully"
    }),201


# put


@app.route("/book/<int:id>",methods=["PUT"])
def update_book(id):

    data=request.json
    title=data["title"]

    conn = sqlite3.connect("book.db")
    cursor = conn.cursor()

    cursor.execute("update book set title=? where id=?",(title,id))
    conn.commit()
    conn.close()

    return jsonify({
        "message":"title updates"
    })


# delete
@app.route("/book/<int:id>",methods=["DELETE"])
def del_book(id):
    conn = sqlite3.connect("book.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM book WHERE id=?",(id,))
    conn.commit()
    conn.close()

    return jsonify({
        "message":"book deleted"
    })    


if __name__=="__main__":
    app.run(debug=True)