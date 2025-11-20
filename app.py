from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DB_NAME = "account.db"

# 初始化資料庫
def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("""
            CREATE TABLE records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT,        -- income or expense
                category TEXT,
                amount REAL,
                date TEXT,
                note TEXT
            )
        """)
        conn.commit()
        conn.close()

@app.route("/")
def index():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM records ORDER BY date DESC")
    records = c.fetchall()
    conn.close()

    return render_template("index.html", records=records)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        type_ = request.form["type"]
        category = request.form["category"]
        amount = float(request.form["amount"])
        date = request.form["date"]
        note = request.form["note"]

        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("""
            INSERT INTO records (type, category, amount, date, note)
            VALUES (?, ?, ?, ?, ?)
        """, (type_, category, amount, date, note))
        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    categories = ["餐飲", "交通", "娛樂", "學習", "購物", "其他"]
    return render_template("add.html", categories=categories)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
