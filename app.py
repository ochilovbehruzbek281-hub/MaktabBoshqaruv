


from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
def database():
    conn = sqlite3.connect("maktab.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = database()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS murojaatlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ota_ona TEXT,
            telefon TEXT,
            oquvchi TEXT,
            sinf TEXT,
            mavzu TEXT,
            xabar TEXT,
            holat TEXT DEFAULT 'Kutilmoqda'
        )
    """)
    conn.commit()
    conn.close()


create_table()

@app.route("/")
@app.route("/index.html")
def home():
    return render_template("index.html")

@app.route("/login")
@app.route("/login.html")
def login():
    return render_template("login.html")

@app.route("/murojaat", methods=["GET", "POST"])
@app.route("/murojaat.html", methods=["GET", "POST"])
def murojaat():
    if request.method == "POST":
        ota_ona = request.form.get("parentName")
        telefon = request.form.get("phone")
        oquvchi = request.form.get("studentName")
        sinf = request.form.get("studentClass")
        mavzu = request.form.get("category")
        xabar = request.form.get("message")

        conn = database()
        conn.execute("""
            INSERT INTO murojaatlar
            (ota_ona, telefon, oquvchi, sinf, mavzu, xabar)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (ota_ona, telefon, oquvchi, sinf, mavzu, xabar))
        conn.commit()
        conn.close()

        return "Murojaatingiz muvaffaqiyatli yuborildi!"

    return render_template("murojaat.html")

@app.route("/murojaatlar")
@app.route("/murojaatlar.html")
def murojaatlar():
    return render_template("murojaatlar.html")

@app.route("/tuzilma")
@app.route("/tuzilma.html")
def tuzilma():
    return render_template("tuzilma.html")

@app.route("/xodimlar")
@app.route("/xodimlar.html")
def xodimlar():
    return render_template("xodimlar.html")

if __name__ == "__main__":
    app.run(debug=True)
