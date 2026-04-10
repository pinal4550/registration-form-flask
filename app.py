import os
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

# ----------------------------
# CONFIG
# ----------------------------
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ----------------------------
# INIT DATABASE
# ----------------------------
def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT,
            dob TEXT,
            gender TEXT,
            email TEXT,
            phone TEXT,
            address TEXT,
            city TEXT,
            state TEXT,
            zip TEXT,
            country TEXT,
            username TEXT,
            password TEXT,
            image TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ----------------------------
# HOME PAGE
# ----------------------------
@app.route("/")
def home():
    return render_template("register.html")


# ----------------------------
# REGISTER USER
# ----------------------------
@app.route("/register", methods=["POST"])
def register():

    full_name = request.form.get("full_name")
    dob = request.form.get("dob")
    gender = request.form.get("gender")
    email = request.form.get("email")
    phone = request.form.get("phone")
    address = request.form.get("address")
    city = request.form.get("city")
    state = request.form.get("state")
    zip_code = request.form.get("zip")
    country = request.form.get("country")
    username = request.form.get("username")
    password = request.form.get("password")
    confirm_password = request.form.get("confirm_password")
    image = request.files.get("image")

    # password check
    if password != confirm_password:
        return render_template("register.html", error="Passwords do not match!")

    # save image
    image_filename = None
    if image and image.filename != "":
        image_filename = image.filename.replace(" ", "_")
        image_path = os.path.join(app.config["UPLOAD_FOLDER"], image_filename)
        image.save(image_path)

    # insert into database
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (
            full_name, dob, gender, email, phone,
            address, city, state, zip, country,
            username, password, image
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        full_name, dob, gender, email, phone,
        address, city, state, zip_code, country,
        username, password, image_filename
    ))

    conn.commit()
    conn.close()

    return render_template("register.html", success="Registration Successful!")


# ----------------------------
# USERS PAGE (DATABASE VIEW)
# ----------------------------
@app.route("/users")
def show_users():

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    return render_template("users.html", users=users)


# ----------------------------
# RUN APP (RENDER READY)
# ----------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)